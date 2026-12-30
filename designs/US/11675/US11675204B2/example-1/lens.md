# Camera lens for an endoscope with a color-separating prism, 6 elements, 16.6 mm, f/4.1

- lens: US11675204B2/example-1
- source: US11675204B2
- example: Example 1, in text.md
- type: camera lens for an endoscope
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.6
- f_number: 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for an endoscope with a color-separating prism from the patent "Scope optical system,
imaging apparatus, and endoscope system" by SONY CORPORATION. It has 6 lens elements. It sits behind
the eyepiece of a rigid endoscope and forms the image on the sensors of the camera head. A prism
behind it separates visible light from the infrared light of a fluorescent dye. The last single lens
moves to focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: 4 mm diameter at the stop.
- Field: image heights up to 2.9.
- Image plane at the printed distance, the last thickness.

| position | object distance | d12 | d14 |
|---|---|---|---|
| 1 | infinity | 2.923 | 3.18 |
| 2 | 1000 | 2.353 | 3.75 |
| 3 | 250 | 1.503 | 4.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.76820/71.7991 | cover plate, plane-parallel plate |
| 2 | infinity | 0 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 11.73 | 1.535 | 1.91048/31.3145 |  |
| 5 | -68.406 | 2.109 | air |  |
| 6 | -17.344 | 0.7 | 1.73432/28.3200 |  |
| 7 | 8.46 | 2.132 | air |  |
| 8 | -7.258 | 2.261 | 1.70444/30.0500 |  |
| 9 | 20.948 | 2.8 | 1.73234/54.6727 |  |
| 10 | -11.199 | 0 | air |  |
| 11 | -55.764 | 1.672 | 1.73234/54.6727 |  |
| 12 | -17.236 | d12 | air |  |
| 13 | 21.247 | 2.113 | 1.69980/55.4589 |  |
| 14 | -47.976 | d14 | air |  |
| 15 | infinity | 1.09 | 1.51500/85.6667 | filter or cover glass, plane-parallel plate |
| 16 | infinity | 0.7 | air |  |
| 17 | infinity | 12 | 1.60718/38.0267 | color-separating prism, plane-parallel plate |
| 18 | infinity | 0.93 | air |  |
| 19 | infinity | 0.7 | 1.51872/64.1664 | filter or cover glass, plane-parallel plate |
| 20 | infinity | 0.5 | 1.51872/64.1664 | filter or cover glass, plane-parallel plate |
| 21 | infinity | 0.4 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.6 | mm | 0.0664 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 16.49 | mm | 0.066 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 16.32 | mm | 0.0653 | printed | Table 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The table holds for an object at 1 m. The spaces for the furthest and the closest object are
  calculated from the printed air-equivalent distance Fb between the lens and the image, with the
  last lens as the focus group (its focal length is the printed f2). The printed focal lengths then
  come out at all three positions.
- Object distances: only "1 m" is printed. The distance for which the image is sharp at the printed
  place is 250 mm for the closest. The furthest setting goes a little past infinity: a far object is
  sharp about 0.27 mm behind the printed image plane. Infinity is used there.
- Aperture: the entrance pupil diameter is printed. The stop is in front of all lenses with power,
  so it is the diameter of the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
