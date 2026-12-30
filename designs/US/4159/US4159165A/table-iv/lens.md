# Zoom lens, 10 elements, 24.5 to 47.5 mm, f/3.8

- lens: US4159165A/table-iv
- source: US4159165A
- example: Table IV in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.5 to 47.5
- f_number: 3.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 24.5 to 47.5 mm at f/3.8. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d19 |
|---|---|---|---|---|
| 1 | 24.5 | 3.8 | 28.03 | 39.04203 |
| 2 | 47.5 | 3.8 | 0.1 | 58.41758 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.914 | 4.31 | 1.723 / 38 | element 1 |
| 2 | 1344.1 | 0.2 | air |  |
| 3 | 81.344 | 3.49 | 1.743 / 49.2 | element 2 |
| 4 | 23.258 | 9.96 | air |  |
| 5 | 243.411 | 2.5 | 1.773 / 49.6 | element 3 |
| 6 | 24.659 | 3.98 | air |  |
| 7 | 28.163 | 4 | 1.699 / 30.1 | element 4 |
| 8 | 115.448 | d8 | air |  |
| 9 | 57.556 | 5 | 1.589 / 42 | element 5 |
| 10 | -17.206 | 7.8 | 1.805 / 25.5 | element 6 |
| 11 | -31.637 | 1 | air |  |
| 12 | 19.584 | 3.5 | 1.673 / 32.2 | element 7 |
| 13 | 158.949 | 0.61 | air |  |
| 14 | -133.809 | 4.57 | 1.805 / 25.5 | element 8 |
| 15 | 23.426 | 1.65 | air |  |
| 16 | 57.142 | 2.97 | 1.805 / 25.5 | element 9 |
| 17 | 25.594 | 1.67 | air |  |
| 18 | 504.434 | 3.7 | 1.67 / 47.2 | element 10 |
| 19 | -25.54 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.11 | printed | Table IV in text.md |
| f_2 | focal length | position 2 | 47.5 | mm | 0.214 | printed | Table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text names an image frame of 24 x 36 mm, half its diagonal is 21.6 mm.
- Stop: the text says "in the lens of Table VI the aperture stop is placed closely before surface
  R9, while in the lens of Table V" it is closely behind surface R11. The sentence speaks about the
  lenses of Tables IV and V, so VI is read as IV here. The distance is not printed; surface 9 is
  taken.
- Misprint corrected: thickness 10 is printed as 1.80 and taken as 7.80. As printed, the focal
  length at the long end is 55.5 mm, not 47.5, and the back focal lengths are 40.9 and 65.3 mm. With
  7.80 both focal lengths follow within 0.4 %, and the back focal lengths are 39.04 and 58.42 mm
  (printed 39.0 and 58.3). It is the only wrong digit that does this.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.064 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
