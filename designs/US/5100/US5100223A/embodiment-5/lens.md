# Video lens, 9 elements, 5.961 to 35.796 mm, f/1.44 to 1.94

- lens: US5100223A/embodiment-5
- source: US5100223A
- example: Fifth embodiment in text.md
- type: video lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.961 to 35.796
- f_number: 1.44 to 1.94
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 5.961 to 35.796 mm at f/1.44 to 1.94. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d10 | d12 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.961 | 2000 | 1.44 | 1 | 15.894 | 6.526 | 2.019 | 0.8770849 |
| 2 | 20.152 | 2000 | not given | 10.55 | 6.344 | 4.324 | 4.222 | 0.8710143 |
| 3 | 35.796 | 2000 | 1.94 | 13.871 | 3.023 | 5.874 | 2.671 | 0.8591423 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.151 | 0.9 | 1.80518 / 25.5 | element 1 |
| 2 | 19.849 | 4.8 | 1.58913 / 61.2 | element 2 |
| 3 | -76.574 | 0.2 | air |  |
| 4 | 14.954 | 2.2 | 1.58913 / 61.2 | element 3 |
| 5 | 27.879 | d5 | air |  |
| 6 | 17.496 | 0.7 | 1.58913 / 61.2 | element 4 |
| 7 | 5.468 | 3.2 | air |  |
| 8 | -8.045 | 0.7 | 1.66672 / 48.4 | element 5 |
| 9 | 6.929 | 2.4 | 1.80518 / 25.5 | element 6 |
| 10 | 97.444 | d10 | air |  |
| 11 | 18.528 | 2.6 | 1.59561 / 56.6 | element 7, asphere |
| 12 | -25.947 | d12 | air |  |
| 13 | 16.225 | 0.7 | 1.84666 / 23.9 | element 8 |
| 14 | 6.821 | 4.2 | 1.6779 / 55.5 | element 9 |
| 15 | -20.544 | d15 | air | asphere |
| 16 | infinity | 8 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.293 | -7.135E-05 | -9.31E-08 | -1.395E-08 | 2.803E-10 |
| 15 | 2.278 | 8.665E-05 | -7.322E-07 | -1.07E-08 | -9.903E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.961 | mm | 0.0238 | printed | Fifth embodiment in text.md |
| f_2 | focal length | position 2 | 20.152 | mm | 0.0806 | printed | Fifth embodiment in text.md |
| f_3 | focal length | position 3 | 35.796 | mm | 0.143 | printed | Fifth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for an object 2 m in front of surface 1; there the image stays in place
  within 0.02 mm at all positions. The object distance 2000 mm is entered.
- The last two surfaces are a plane plate of 8 mm (filter and window of the camera tube or chip)
  whose index is not printed; it is entered as air. With glass of the index 1.516 the image lies 2.7
  mm further back and the spherical aberration is a little smaller.
- D, E, F and G are the aspheric terms of 4th to 10th order, K the conic constant.
- The text prints only surfaces 11 to 17 and says that the lens groups I and II are those of
  "Embodiment 1". With those of the third embodiment (same spaces, the other scale) the printed
  focal lengths come out; they are used.
- The table was read by an AI from the text of the patent and traced before it was taken.
