# Zoom lens for compact cameras, 4 elements, 26.08 to 49.51 mm, f/11.24 to 8.2

- lens: US5270867A/example-1
- source: US5270867A
- example: Example 1 in text.md
- type: zoom lens for compact cameras
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 26.08 to 49.51
- f_number: 11.24 to 8.2
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens for compact cameras by Eastman Kodak Company from the patent "Compact zoom lens having a
weak front lens group". It has 4 elements with spherical surfaces only. The focal length is 26.08 to
49.51 mm at f/11.24 to 8.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm); the Abbe number is printed beside it.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d9 |
|---|---|---|---|---|
| 1 | 49.51 | 11.24 | 0.91 | 35.22828 |
| 2 | 34.65 | 9.4 | 3.85 | 18.50545 |
| 3 | 26.08 | 8.2 | 7.08 | 8.82634 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.8 | 2 | 1.589 / 61.3 | element 1 |
| 2 | 11.51 | 3.34 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | -66.23 | 6.25 | 1.772 / 49.7 | element 2 |
| 5 | -9.4 | 0.79 | air |  |
| 6 | -6.6 | 4.03 | 1.834 / 37.2 | element 3 |
| 7 | -8.67 | d7 | air |  |
| 8 | -12.22 | 1.5 | 1.702 / 41.2 | element 4 |
| 9 | -115.78 | d9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 49.51 | mm | 0.61 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 34.65 | mm | 0.61 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 26.08 | mm | 0.61 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths calculated from the table are up to 1.1 % longer than the printed ones.
- Clear apertures, surface by surface: 10.12, 8.32, 3.75, 4.22, 9.01, 9.11, 12.87, 17.05, 22.01.
- Examples 6, 8, 9 and 10 of this patent are the same lenses as examples 1 to 4 of US5270861A and
  are filed there.
- The table was read by an AI from the text of the patent and traced before it was taken.
