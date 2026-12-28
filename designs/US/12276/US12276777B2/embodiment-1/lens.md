# Wide-angle lens, 7 elements, 2.01 mm, f/2

- lens: US12276777B2/embodiment-1
- source: US12276777B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.01
- f_number: 2
- half_field_deg: 93.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Photographing module". It has 7 elements and 10 aspheric
surfaces. The focal length is 2.01 mm at f/2, with a half field of 93.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 93.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.906 | 0.661 | 1.773 / 49.6 | element 1 |
| 2 | 2.369 | 1.704 | air |  |
| 3 | 5.601 | 0.565 | 1.544 / 56 | element 2, asphere |
| 4 | 1.438 | 0.609 | air | asphere |
| 5 | 4.829 | 1.272 | 1.904 / 31.3 | element 3 |
| 6 | -8.968 | 0.476 | air |  |
| 7 | infinity | 0.086 | air | stop |
| 8 | 4.993 | 1.105 | 1.544 / 56 | element 4, asphere |
| 9 | -2.662 | 0.202 | air | asphere |
| 10 | -14.31 | 0.522 | 1.671 / 19.2 | element 5, asphere |
| 11 | 2.279 | 0.213 | air | asphere |
| 12 | 3.925 | 1.48 | 1.544 / 56 | element 6, asphere |
| 13 | -11.191 | 0.938 | air | asphere |
| 14 | 2.035 | 1.214 | 1.544 / 56 | element 7, asphere |
| 15 | 4.189 | 0.6 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.705 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -45.298 | -3.1252E-02 | 6.5872E-03 | -9.6706E-05 | -3.1451E-04 | 4.7383E-05 | 4.6637E-06 | -1.0326E-06 |
| 4 | -1.9398 | -1.3989E-02 | 2.0591E-02 | -6.3863E-03 | 2.2166E-03 | -3.2507E-04 | -1.8711E-04 | 1.0316E-04 |
| 8 | -2.9096 | 2.4777E-02 | -1.215E-02 | 1.7367E-02 | -1.0222E-03 | -1.6274E-02 | 1.2937E-02 | -3.2979E-03 |
| 9 | -1.7416 | -2.9065E-02 | 1.9746E-03 | 3.2175E-02 | -2.9232E-02 | 5.2811E-03 | 2.5273E-03 | -1.0158E-03 |
| 10 | 108 | -1.4354E-01 | 5.446E-02 | 6.1999E-03 | -2.2899E-02 | 1.0791E-02 | -4.4244E-03 | 1.0182E-03 |
| 11 | -4.9702 | -6.7933E-02 | 3.3225E-02 | -6.4885E-03 | -7.0213E-04 | 3.0974E-04 | 3.7984E-05 | -1.3839E-05 |
| 12 | -2.2781 | -6.277E-03 | -1.1228E-02 | 6.7912E-03 | -1.7048E-03 | 6.2952E-05 | 4.6708E-05 | -5.9348E-06 |
| 13 | 6.9201 | -5.0674E-02 | 2.0684E-02 | -7.0544E-03 | 1.2501E-03 | -2.2342E-05 | -2.9346E-05 | 3.5486E-06 |
| 14 | -3.7921 | -1.4246E-03 | -6.1911E-04 | 1.223E-04 | -3.1188E-05 | 9.0812E-07 | 4.3017E-07 | -3.0658E-08 |
| 15 | -0.089763 | -1.8559E-02 | 1.8364E-03 | -1.5884E-04 | -5.5151E-06 | 1.3798E-06 | -1.5306E-08 | -3.4954E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.01 | mm | 0.00804 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.72 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.35 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.87 | mm | 0.023 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.51 | mm | 0.0441 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 6.04 | mm | 0.0483 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element5` (calculated -2.89326): about 0.9% low for the printed index
  1.671/19.2; consistent with focal lengths computed at a longer-than-listed reference (near 546-555
  nm).
