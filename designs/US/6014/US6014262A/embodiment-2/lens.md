# Collimator lens of a laser scanner, 5 elements, NA 0.3, embodiment 2

- lens: US6014262A/embodiment-2
- source: US6014262A
- example: Embodiment 2, Table 2 in text.md
- type: collimator lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.667
- wavelength_um: 0.6327999999999999
- reading: AI

## Description

A collimator lens by Fuji Photo Optical for a laser scanner. The table runs from the parallel beam
to the light source. All lengths are for a focal length of 100 mm; the patent scales the lens as
needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 632.8 nm, the design wavelength; Abbe number at the d line.

## System

- Object at infinity.
- Stop: 5.56 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.54 | 25.95 | 1.546 / 45.8 | element 1 |
| 2 | -127.69 | 14.83 | air |  |
| 3 | 212.35 | 12.47 | 1.546 / 45.8 | element 2 |
| 4 | 106.35 | 39.59 | air |  |
| 5 | 158.44 | 49.53 | 1.616 / 63.3 | element 3 |
| 6 | -158.44 | 13.65 | air |  |
| 7 | 103.37 | 44.31 | 1.616 / 63.3 | element 4 |
| 8 | 18244.38 | 8.93 | air |  |
| 9 | -150.51 | 11.96 | 1.546 / 45.8 | element 5 |
| 10 | -9838.72 | 73.15 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 2, Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 73.15 | mm | 0.8 | printed | Embodiment 2, Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: from the printed numerical aperture 0.3 on the side of the light source.
- A cover glass of 14.4 mm (index 1.515) stands in front of the light source. Its place is not
  printed, so it is not in the table.
- Table 2 prints no indices; they are printed in claim 10 with the same numbers.
- The table was read by an AI from the text of the patent and traced before it was taken.
