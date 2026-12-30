# Miniature camera lens, 6 elements, 3.658 mm, f/2

- lens: US10795129B2/embodiment-1
- source: US10795129B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.658
- f_number: 2
- half_field_deg: 43.83
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.658 mm at f/2, with a half field of
43.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.12 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.476 | 0.241 | 1.5732 / 47.81 | element 1, asphere |
| 2 | 3.329 | 0.051 | air | asphere |
| 3 | 3.08 | 0.64 | 1.5619 / 70 | element 2, asphere |
| 4 | 26.779 | 0.062 | air | asphere |
| 5 | 3.752 | 0.23 | 1.6638 / 23.5 | element 3, asphere |
| 6 | 2.393 | 0.183 | air | asphere |
| 7 | 5.76 | 0.533 | 1.5431 / 69.99 | element 4, asphere |
| 8 | -38.893 | 0.479 | air | asphere |
| 9 | -3.866 | 0.453 | 1.7119 / 70 | element 5, asphere |
| 10 | -6.323 | 0.083 | air | asphere |
| 11 | 1.628 | 0.966 | 1.7478 / 59.33 | element 6, asphere |
| 12 | 1.371 | 0.462 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.456 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.25618 | -2.4463582E-02 | -1.2113077E-02 | -1.382165E-02 | 2.8824189E-02 | 1.008139E-03 | -5.96807E-03 | -1.0669828E-02 |
| 2 | 4.1536 | -1.6683908E-02 | -6.1788235E-02 | 4.3726139E-02 | 1.5419404E-02 | -2.4677149E-02 | -3.1517986E-02 | 8.252208E-03 |
| 3 | 6.9106 | 7.475638E-03 | -5.592609E-02 | -4.0387669E-02 | 2.3728416E-02 | -8.03286E-03 | 1.2702066E-02 | -6.0650289E-02 |
| 4 | -2477.5 | -6.6332699E-02 | 2.2184891E-02 | -1.3147734E-01 | 5.9121367E-02 | 9.327317E-03 | -1.3670044E-02 | 2.89212E-04 |
| 5 | -8.9814 | -1.4918421E-01 | 3.0775291E-02 | -2.5846974E-02 | -3.2660161E-02 | 8.3888904E-02 | -3.3546092E-02 | 9.91251E-04 |
| 6 | -10.201 | -1.9175583E-02 | 3.7029211E-02 | -1.3472883E-01 | 2.025775E-01 | -1.2308846E-01 | 3.3383545E-02 | -4.228633E-03 |
| 7 | -36.93 | 6.258521E-03 | -1.4352349E-02 | 6.6759423E-02 | -5.5943038E-02 | -2.537173E-03 | 2.4924091E-02 | -8.975845E-03 |
| 8 | 771.63 | -1.9076046E-02 | -8.0695111E-02 | 1.2566034E-01 | -9.6729523E-02 | 4.2896648E-02 | -6.443359E-03 | -2.66053E-04 |
| 9 | -77.906 | 1.4256517E-01 | -2.9476588E-01 | 3.941406E-01 | -4.38343E-01 | 3.051403E-01 | -1.1610185E-01 | 1.7823306E-02 |
| 10 | -4.7495 | -9.4050722E-02 | 2.1127236E-01 | -2.6280552E-01 | 1.7431266E-01 | -6.5246257E-02 | 1.27E-02 | -9.78E-04 |
| 11 | -11.955 | -9.4050722E-02 | 3.0879278E-02 | -3.189707E-03 | 4.93537E-05 | 4.21E-05 | 1.51E-06 | -9.82E-07 |
| 12 | -5.954 | -1.3772764E-01 | 1.5923648E-02 | -2.682862E-03 | 1.83405E-04 | 2.8E-06 | -6.43E-07 | -3.27E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.658 | mm | 0.0146 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11
  (-0.094050722), so one of the two was probably copied by mistake. With the printed numbers rays
  off the axis do not meet in a sharp point. The other lenses of this applicant from the same time
  have the same fault. The number is as printed.
