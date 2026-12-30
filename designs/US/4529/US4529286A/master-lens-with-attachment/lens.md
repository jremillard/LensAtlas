# Camera lens with a beam splitter behind it, 55 mm, f/1.92

- lens: US4529286A/master-lens-with-attachment
- source: US4529286A
- example: the numerical data in text.md
- type: camera lens with converter
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55.253
- f_number: 1.92
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens of 50 mm focal length by Olympus with an attachment behind it from the patent
"Attachment lens system for single-lens reflex cameras". A negative lens makes the light nearly
parallel, a beam splitter cube of glass sends part of it to a focus sensor, and two positive lenses
form the picture. The focal length grows 1.07 times.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6, the plane surface in air between the two halves of the camera lens. The text does
  not name it as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.79 | 4.5 | 1.78472 / 25.68 | element 1 |
| 2 | 130.283 | 0.15 | air |  |
| 3 | 21.458 | 6.59 | 1.60311 / 60.7 | element 2 |
| 4 | 349.306 | 1.3 | 1.78472 / 25.71 | element 3 |
| 5 | 14.989 | 6.6 | air |  |
| 6 | infinity | 6.4 | air |  |
| 7 | -15.134 | 1.65 | 1.72875 / 28.46 | element 4 |
| 8 | -490.538 | 5.6 | 1.8061 / 40.95 | element 5 |
| 9 | -20.316 | 0.15 | air |  |
| 10 | 246.577 | 3.23 | 1.8061 / 40.95 | element 6 |
| 11 | -48.6843 | 1.131 | air |  |
| 12 | -39.3435 | 1.5 | 1.78472 / 25.68 | element 7 |
| 13 | 107.0696 | 1.3171 | air |  |
| 14 | infinity | 14 | 1.51633 / 64.15 |  |
| 15 | infinity | 1.2 | air |  |
| 16 | -301.8584 | 5.2 | 1.7725 / 49.66 | element 8 |
| 17 | -45.4806 | 0.15 | air |  |
| 18 | -135.026 | 5 | 1.8061 / 40.95 | element 9 |
| 19 | -46.1049 | 38.21494 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_element7 | focal length of element 7 |  | -36.5 | mm | 0.146 | printed | numerical data in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length f_2 of the two rear lenses is printed as 36.5. The table gives 38.89. The ratio
  38.89 / 36.5 = 1.065 is the printed magnification 1.07, so the table is right and the printed f_2
  is not.
- The F-number is the one of the camera lens times 1.065.
- The table was read by an AI from the text of the patent and traced before it was taken.
