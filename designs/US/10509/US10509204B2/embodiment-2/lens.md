# Miniature camera lens, 7 elements, 4.173 mm, f/2

- lens: US10509204B2/embodiment-2
- source: US10509204B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.173
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.173 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.856 | 0.531 | 1.5346 / 56.1 | element 1, asphere |
| 2 | 3.772 | 0.133 | air | asphere |
| 3 | 2.479 | 0.237 | 1.6598 / 24 | element 2, asphere |
| 4 | 2.045 | 0.054 | air | asphere |
| 5 | 2.869 | 0.342 | 1.5346 / 56.1 | element 3, asphere |
| 6 | 5.043 | 0.324 | air | asphere |
| 7 | -10.959 | 0.268 | 1.6355 / 24 | element 4, asphere |
| 8 | -2.877 | 0.025 | air | asphere |
| 9 | 1106.185 | 0.443 | 1.8513 / 24 | element 5, asphere |
| 10 | 4.864 | 0.362 | air | asphere |
| 11 | 2.216 | 0.499 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 2.867195 | 0.658 | air | asphere |
| 13 | 4.052064 | 0.529 | 1.6355 / 24 | element 7, asphere |
| 14 | 1.73171 | 0.219 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.30131 | -0.00242941 | -0.024578672 | 0.005817617 | 1.32864E-04 | -5.71392E-04 | -6.78298E-04 | 2.66764E-04 |
| 2 | -3.0266 | 0.061782653 | -0.42242456 | 0.6483774 | -0.4665856 | 0.10770432 | 0.047546368 | -0.024307302 |
| 3 | -7.2295 | 0.1022732 | -0.6211805 | 0.91047655 | -0.663552 | 0.1993728 | 0.01327104 | -0.018992333 |
| 4 | 1.5255 | 0.082941211 | -0.48421548 | 0.41830619 | -0.1795072 | 0.003319808 | -0.003745382 | 0.004908646 |
| 5 | 3.0177 | 0.08266837 | -0.20134217 | 0.1155661 | -0.0630272 | -5.3801E-04 | 0.008137114 | -0.001527972 |
| 6 | -76.534 | -0.007107173 | -0.046494906 | 0.11875719 | -0.1732608 | 0.05609472 | 0.042098688 | -0.030005658 |
| 7 | 44.964 | -0.12502934 | 0.051328087 | 0.018526496 | -0.01407488 | -0.0283648 | 0.012099584 | 0.010040115 |
| 8 | 0.51802 | -0.089545232 | 0.062785378 | -0.009595433 | 0.003920384 | -0.001767014 | -0.01482752 | 0.022062694 |
| 9 | -4.9557E+12 | -0.04201657 | -0.025951331 | 2.8928E-04 | -0.004442624 | -7.6841E-04 | 7.2917E-04 | -8.1068E-04 |
| 10 | 0.67404 | -0.057500869 | -0.004802602 | 0.007208189 | -0.002042368 | 4.12672E-04 | -1.55E-05 | -3.38E-05 |
| 11 | 0.035857 | -0.086563033 | -4.06406E-04 | 4.22087E-04 | 2.69722E-04 | -9.78E-06 | 3.31E-06 | -3.07E-06 |
| 12 | 0.11491 | -0.046128716 | -0.010764035 | 0.004759944 | -8.74496E-04 | 6.99E-05 | 1.11E-06 | -4.29E-07 |
| 13 | -0.29805 | -0.16738378 | 0.043404016 | -0.004292846 | -1.04E-05 | 1.1E-05 | 2E-07 | 9.54E-08 |
| 14 | -7.0477 | -0.073004617 | 0.014497842 | -0.002142339 | 1.5063E-04 | 2.36E-05 | -5.53E-06 | 2.89E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.173 | mm | 0.0167 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
