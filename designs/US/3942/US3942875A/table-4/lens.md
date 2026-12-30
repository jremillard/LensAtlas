# Camera lens, 7 elements, 100 mm, f/1.9

- lens: US3942875A/table-4
- source: US3942875A
- example: Table IV in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Ponder & Best, Inc. from the patent "Wide aperture long focal length lens". It has
7 elements with spherical surfaces only. The focal length is 100 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 9.6075 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.7761 | 9 | 1.58913 / 61.3 | element 1 |
| 2 | 1158.7859 | 0.25 | air |  |
| 3 | 44.3752 | 15.792 | 1.5168 / 64.2 | element 2 |
| 4 | 68.2001 | 3.5 | air |  |
| 5 | -133.809 | 3 | 1.76182 / 26.2 | element 3 |
| 6 | 34.2235 | 19.215 | air |  |
| 7 | 79.8431 | 5.777 | 1.72342 / 38 | element 4 |
| 8 | -45.803 | 3.341 | air |  |
| 9 | -40.1509 | 2.7 | 1.64769 / 33.8 | element 5 |
| 10 | -98.8379 | 1 | air |  |
| 11 | 116.9509 | 3.5 | 1.74077 / 27.8 | element 6 |
| 12 | -67.5594 | 2.869 | air |  |
| 13 | -55.5673 | 1.6 | 1.78472 / 25.7 | element 7 |
| 14 | 132.8154 | 40.497 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Table IV in text.md |
| bf | paraxial focus from the last surface |  | 40.497 | mm | 0.06 | printed | Table IV in text.md |
| f_corr | focal length of the last two lenses | surfaces 11 to 14 | -621.39 | mm | 2.5 | printed | text.md, below Table IV |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the lens is made for the picture of 24 x 36 mm. Half of its diagonal is 21.6 mm.
- Stop: the text says that it is behind the second lens group, that is in this space.
- Radius R2 is printed as -1158.7859. Used: +1158.7859. With it the focal length is 99.99 mm and the
  image distance 40.53 mm; with the minus sign they are 91.75 and 32.48 mm.
- Claim 3 prints R11 as -116.9509. The + of the table gives the printed focal length of the last two
  lenses, -621.39 mm.
- For a near object (1202.2 mm) the space after surface 10 is 11.002 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
