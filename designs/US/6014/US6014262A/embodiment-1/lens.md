# Collimator lens of a laser scanner, 5 elements, NA 0.3, embodiment 1

- lens: US6014262A/embodiment-1
- source: US6014262A
- example: Embodiment 1, Table 1 in text.md
- type: collimator lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.667
- wavelength_um: 0.83
- reading: AI

## Description

A collimator lens by Fuji Photo Optical for a laser scanner. The table runs from the parallel beam
to the light source. All lengths are for a focal length of 100 mm; the patent scales the lens as
needed.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 830 nm, the design wavelength; Abbe number at the d line.

## System

- Object at infinity.
- Stop: 6.65 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.11 | 28.75 | 1.539 / 45.8 | element 1 |
| 2 | -140.86 | 11.02 | air |  |
| 3 | 245.86 | 8.31 | 1.539 / 45.8 | element 2 |
| 4 | 104.51 | 39.51 | air |  |
| 5 | 162.53 | 45.48 | 1.61 / 63.3 | element 3 |
| 6 | -133.61 | 8.19 | air |  |
| 7 | 110.38 | 27.02 | 1.61 / 63.3 | element 4 |
| 8 | -3525.89 | 8.42 | air |  |
| 9 | -155.09 | 8.03 | 1.539 / 45.8 | element 5 |
| 10 | -3630.59 | 101.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1, Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 101.7 | mm | 0.25 | printed | Embodiment 1, Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: from the printed numerical aperture 0.3 on the side of the light source.
- A cover glass of 5 mm (index 1.51) stands in front of the light source. Its place is not printed,
  so it is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
