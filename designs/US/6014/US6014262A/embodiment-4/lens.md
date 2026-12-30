# Collimator lens of a laser scanner, 5 elements, NA 0.3, embodiment 4

- lens: US6014262A/embodiment-4
- source: US6014262A
- example: Embodiment 4, Table 4 in text.md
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
- Stop: 6.57 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.97 | 32.97 | 1.539 / 45.8 | element 1 |
| 2 | -162.53 | 6.67 | air |  |
| 3 | 306.64 | 6.67 | 1.539 / 45.8 | element 2 |
| 4 | 102.27 | 38.68 | air |  |
| 5 | 195.18 | 41.29 | 1.61 / 63.3 | element 3 |
| 6 | -118.88 | 7.08 | air |  |
| 7 | 118.76 | 25.03 | 1.61 / 63.3 | element 4 |
| 8 | -1100.81 | 7.27 | air |  |
| 9 | -167.13 | 6.67 | 1.539 / 45.8 | element 5 |
| 10 | -1542.34 | 120.09 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 4, Table 4 in text.md |
| bf | paraxial focus from the last surface |  | 120.09 | mm | 0.25 | printed | Embodiment 4, Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: from the printed numerical aperture 0.3 on the side of the light source.
- A cover glass of 5 mm (index 1.51) stands in front of the light source. Its place is not printed,
  so it is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
