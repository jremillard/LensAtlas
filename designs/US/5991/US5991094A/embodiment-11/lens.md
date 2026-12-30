# Camera lens, 3 elements, 36 to 58.5 mm, f/5.9 to 9.31

- lens: US5991094A/embodiment-11
- source: US5991094A
- example: TABLE 14 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 58.5
- f_number: 5.9 to 9.31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Co., Ltd. from the patent "Zoom lens system for a lens shutter camera". It
has 3 elements and 4 aspheric surfaces. The focal length is 36 to 58.5 mm at f/5.9 to 9.31. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d7 |
|---|---|---|---|---|
| 1 | 36 | 5.9 | 6.492 | 13.47692 |
| 2 | 46 | 6.99 | 3.96 | 25.64886 |
| 3 | 58.5 | 9.31 | 2 | 40.93645 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.073 | 7.116 | 1.493 / 58.34 | element 1, asphere |
| 2 | -8.067 | 1 | air | asphere |
| 3 | infinity | d3 | air | stop |
| 4 | -17.119 | 5 | 1.62017 / 24.01 | element 2, asphere |
| 5 | -20.145 | 3.4 | air | asphere |
| 6 | -6.688 | 3.349 | 1.67339 / 29.25 | element 3 |
| 7 | -12.853 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.1911E-04 | 7.2617E-06 | -1.1519E-06 | 2.3222E-08 | -2.0128E-09 | 1.7255E-10 | 0 |
| 2 | 0 | 2.0926E-05 | -1.7768E-06 | 3.2896E-07 | -1.5209E-08 | -5.1511E-10 | 4.6299E-11 | 0 |
| 4 | 0 | 1.7544E-04 | 5.0044E-07 | 2.1106E-07 | -1.4237E-09 | -1.3854E-10 | 2.2923E-12 | 6.0774E-14 |
| 5 | 0 | -1.0549E-04 | 3.8992E-06 | -1.9686E-07 | 1.936E-09 | 4.7514E-11 | -1.0787E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.06 | printed | TABLE 14 in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.06 | printed | TABLE 14 in text.md |
| f_3 | focal length | position 3 | 58.5 | mm | 0.06 | printed | TABLE 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic value ε is printed as 0.10000 x 10, which is 1: a plain sphere plus the printed terms.
- The ε of surfaces 2 and 5 is printed as "0.10000 x 1", with the last 0 lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
