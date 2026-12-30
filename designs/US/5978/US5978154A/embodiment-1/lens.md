# Compact camera zoom of gradient glass lenses, 36-68.1 mm, embodiment 1

- lens: US5978154A/embodiment-1
- source: US5978154A
- example: Embodiment 1
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: radial gradient index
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

| position | focal length | F-number | half field (deg) | d2 | d4 | d5 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | 31.7 | 60.345 | 3 | 41.6338 |
| 2 | 49.991 | 5.1 | 23.5 | 33.945 | 11.045 | 40.4014 |
| 3 | 68.123 | 5.8 | 17.4 | 15.86 | 19 | 41.2769 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4037.631 | 2.5 | gradient 1 | asphere |
| 2 | 58.415 | d2 | air | asphere |
| 3 | 14.413 | 12.53 | gradient 2 | asphere |
| 4 | 23.023 | d4 | air | asphere |
| 5 | infinity | d5 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.2634139E-06 | 3.7579363E-09 | 1.5751882E-12 | -1.1685814E-14 | 2.4917647E-17 |
| 2 | 0 | 1.1036103E-06 | 2.8156342E-08 | -3.8415734E-11 | -1.5216762E-14 | 1.2647225E-16 |
| 3 | 0 | -1.955341E-05 | -1.0603902E-07 | 1.5130429E-09 | 4.1388087E-12 | -2.7649338E-14 |
| 4 | 0 | 1.3869451E-04 | 1.1450484E-06 | 1.7213533E-09 | -1.29489E-10 | 1.5656087E-12 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.65446 | 1.8547494E-04 | -5.7615573E-07 | 1.5723864E-10 | 9.0975547E-13 |
| 1 | 0.6563 | 1.64881 | 1.9486233E-04 | -5.8630706E-07 | 1.6477082E-10 | 9.0997387E-13 |
| 1 | 0.4861 | 1.66814 | 1.5675022E-04 | -4.9493341E-07 | -6.8683695E-11 | 1.1831078E-12 |
| 2 | 0.5876 | 1.63854 | 5.9370375E-05 | -2.5636093E-06 | -3.5767477E-08 | 4.3083265E-10 |
| 2 | 0.6563 | 1.63507 | 5.4021718E-05 | -2.6396527E-06 | -3.3838161E-08 | 4.1322478E-10 |
| 2 | 0.4861 | 1.64655 | 7.4927284E-05 | -2.5768003E-06 | -3.600965E-08 | 4.4169366E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | heading of the table |
| f_2 | focal length | position 2 | 49.991 | mm | 0.2 | printed | heading of the table |
| f_3 | focal length | position 3 | 68.123 | mm | 0.272 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N2 of the first gradient at 656.3 nm as -0.58630706 x 10^- without the power.
  The other two colors have 10^-6, which is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
