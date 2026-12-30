# Collimator lens of a laser scanner, 5 elements, NA 0.3, embodiment 3

- lens: US6014262A/embodiment-3
- source: US6014262A
- example: Embodiment 3, Table 3 in text.md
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
- Stop: 6.38 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -73.87 | 29.68 | 1.539 / 45.8 | element 1 |
| 2 | -146.32 | 10.11 | air |  |
| 3 | 258.25 | 6.82 | 1.539 / 45.8 | element 2 |
| 4 | 105.04 | 39.49 | air |  |
| 5 | 167.74 | 44.69 | 1.61 / 63.3 | element 3 |
| 6 | -128.17 | 6.67 | air |  |
| 7 | 114.39 | 21.4 | 1.61 / 63.3 | element 4 |
| 8 | -2088.16 | 7.67 | air |  |
| 9 | -160.78 | 6.67 | 1.539 / 45.8 | element 5 |
| 10 | -2594.99 | 111.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3, Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 111.75 | mm | 0.25 | printed | Embodiment 3, Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: from the printed numerical aperture 0.3 on the side of the light source.
- A cover glass of 5 mm (index 1.51) stands in front of the light source. Its place is not printed,
  so it is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
