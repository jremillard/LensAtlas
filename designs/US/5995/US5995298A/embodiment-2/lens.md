# Zoom lens, 3 elements, 31.742 mm, f/5.8

- lens: US5995298A/embodiment-2
- source: US5995298A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.742
- f_number: 5.8
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 3 elements and one
aspheric surface. The focal length is 31.742 mm at f/5.8, with a half field of 34.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.29 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.898 | 2.6 | 1.58364 / 30.3 | element 1, asphere |
| 2 | -46.69 | 0.58 | air |  |
| 3 | 449.55 | 3.59 | 1.49023 / 57.6 | element 2 |
| 4 | -7.717 | 13.428 | air |  |
| 5 | -12.836 | 2.13 | 1.49023 / 57.6 | element 3 |
| 6 | 2554.35 | 13.326806 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 11.35691 | -1.0364E-04 | 4.7437E-10 | -3.8889E-15 | -5.4394E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.742 | mm | 0.127 | printed | lens table of Embodiment 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -26.18 | mm | 0.209 | printed | lens table of Embodiment 2 in text.md |
| f_element1 | focal length of element 1 in air |  | -42.63 | mm | 0.341 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | 15.52 | mm | 0.124 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 13.3268). The
  patent means something else, or the number was misread.
