# Relay lens, 12 elements, -220.42 mm

- lens: US12724339B2/example-4
- source: US12724339B2
- example: Example 4, in text.md
- type: relay lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -220.42
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Canon from a patent on attachment optical systems. It has 12 elements. The focal
length is -220.42 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 15 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1786.
- Field: object heights up to 14.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.333 | 1.4 | 1.5927 / 35.3 | element 1 |
| 2 | 281.995 | 12 | 1.95906 / 17.5 | element 2 |
| 3 | -35.412 | 10 | air |  |
| 4 | 499.448 | 1.4 | 1.72825 / 28.5 | element 3 |
| 5 | 26.958 | 16 | 1.6516 / 58.5 | element 4 |
| 6 | -133.973 | 23.3 | air |  |
| 7 | infinity | 23.3 | air |  |
| 8 | 25.441 | 8.84 | 1.755 / 52.3 | element 5 |
| 9 | -487.463 | 0.1 | air |  |
| 10 | 19.827 | 3.73 | 1.7725 / 49.6 | element 6 |
| 11 | 43.426 | 1.65 | air |  |
| 12 | -1519.289 | 0.8 | 1.89286 / 20.4 | element 7 |
| 13 | 13.306 | 3.65 | air |  |
| 14 | infinity | 9 | 1.51633 / 64.1 | prism, unfolded |
| 15 | infinity | 9 | 1.51633 / 64.1 | prism, unfolded |
| 16 | infinity | 2.1 | air |  |
| 17 | -15.89 | 1 | 1.86966 / 20 | element 8 |
| 18 | 165.637 | 1.3 | air |  |
| 19 | -53.263 | 3.03 | 1.95375 / 32.3 | element 9 |
| 20 | -24.054 | 0.1 | air |  |
| 21 | 116.951 | 3.9 | 1.95906 / 17.5 | element 10 |
| 22 | -25.621 | 0.1 | air |  |
| 23 | 24.154 | 8.6 | 1.7725 / 49.6 | element 11 |
| 24 | -20.963 | 1 | 1.8081 / 22.8 | element 12 |
| 25 | 30.816 | 23.13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -220.42 | mm | -0.8797 | printed | lens table of Example 4 in text.md |
| m | magnification of the picture of the imaging lens |  | -0.6 |  |  | printed | lens table of Example 4 in text.md |
| bf | paraxial image from the last surface of the table |  | 23.13 | mm | 0.1 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The imaging lens in front, 50 mm long in focus, is not given. The table prints its place, 65 mm in
  front of surface 1. A thin lens there makes its picture -15 mm behind surface 1. That picture is
  the object here, so its distance is negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
