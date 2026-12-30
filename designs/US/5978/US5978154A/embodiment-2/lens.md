# Compact camera zoom of gradient glass lenses, 36-68.2 mm, embodiment 2

- lens: US5978154A/embodiment-2
- source: US5978154A
- example: Embodiment 2
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera with very few lenses. The index of the glass changes with the
distance from the axis, which replaces further lenses that would correct the color errors. From
Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d7 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 32.05 | 42.658 | 3 | 46.1897 |
| 2 | 50 | 5.1 | 23.5 | 22.394 | 11.045 | 46.7758 |
| 3 | 68.2 | 5.8 | 17.45 | 8.489 | 22.5 | 46.5406 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.008 | 1.5 | 1.74400/44.93 |  |
| 2 | 19.911 | 5.15 | air |  |
| 3 | 31.795 | 5.5 | 1.71736/29.42 |  |
| 4 | 86.076 | d4 | air | asphere |
| 5 | 16.201 | 14 | gradient 1 | asphere |
| 6 | 35.288 | d6 | air | asphere |
| 7 | infinity | d7 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -7.9212103E-06 | 2.9111842E-08 | -5.2063633E-10 | 4.2825696E-12 | -2.2550327E-14 | 6.3015766E-17 | -7.1706759E-20 |
| 5 | 0 | -2.2144183E-05 | -2.2122743E-07 | 1.6723337E-09 | 1.6617084E-11 | -1.0125386E-13 | 0 | 0 |
| 6 | 0 | 1.3270385E-04 | 3.5003003E-07 | 4.8925607E-09 | -6.4250783E-11 | -1.8667289E-14 | 0 | 0 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.63854 | 9.7214773E-05 | -3.0358299E-06 | -3.0714188E-08 | 3.4342883E-10 |
| 1 | 0.6563 | 1.63507 | 9.0841969E-05 | -2.9332896E-06 | -3.4260219E-08 | 3.7243574E-10 |
| 1 | 0.4861 | 1.64655 | 1.1125049E-04 | -2.9230969E-06 | -3.5004636E-08 | 3.811615E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | heading of the table |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | heading of the table |
| f_3 | focal length | position 3 | 68.2 | mm | 0.273 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
