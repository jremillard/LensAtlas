# Zoom lens with gradient glass in the moving groups, example 4

- lens: US4842386A/example-4
- source: US4842386A
- example: Example 4
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera in which five of the seven lenses are made of gradient glass, four
with the index changing with the distance from the axis and one along the axis. The front group and
the negative group are single lenses. The table is scaled to a focal length of 100 at the wide end.
From Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index of the gradients with a column N0: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance
  from the axis. It does not change along the axis.
- Index of the gradients with the columns term and value: n(r, z) = sum of N_ij r^i z^j. The term
  N20 is the coefficient of r², N01 the one of z. r is the distance from the axis, z is measured
  from the vertex of the surface where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4358, 0.5876 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d13 |
|---|---|---|---|---|---|---|
| 1 | 100 | 4.5 | 15.4 | 6.1093 | 19.4808 | 56.6557 |
| 2 | 178 | 4.5 | not given | 60.9511 | 10.5103 | 56.6859 |
| 3 | 249 | 4.5 | 6.3 | 80.5207 | 2.5538 | 56.7174 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.141 | 6.45 | gradient 1 |  |
| 2 | -364.417 | d2 | air |  |
| 3 | 1791.055 | 11.89 | gradient 2 |  |
| 4 | -232.978 | d4 | air |  |
| 5 | 58.465 | 3.11 | gradient 3 |  |
| 6 | -310.15 | 0.13 | air |  |
| 7 | 33.218 | 5.94 | gradient 4 |  |
| 8 | -105.627 | 1.92 | 1.76182/26.7 |  |
| 9 | 144.548 | 22.45 | air |  |
| 10 | 78.968 | 3.74 | gradient 5 |  |
| 11 | -129.162 | 13.14 | air |  |
| 12 | -18.251 | 2.55 | 1.51633/65.0 |  |
| 13 | -63.48 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | -1.03484E-05 | -1.43773E-09 | -3.7726E-13 | -3.27796E-15 |
| 1 | 0.4358 | 1.61539 | -1.46124E-06 | 7.45671E-09 | -7.54785E-12 | -1.90601E-14 |
| 2 | 0.5876 | 1.51633 | 1.18942E-03 | 2.19747E-07 | 1.65985E-12 | -2.56728E-13 |
| 2 | 0.4358 | 1.52621 | 1.19257E-03 | 2.09285E-07 | 1.45862E-10 | -2.57532E-13 |
| 3 | 0.5876 | 1.60311 | -1.49443E-04 | 1.68071E-08 | 2.21414E-11 | -7.55521E-14 |
| 3 | 0.4358 | 1.61539 | -1.27794E-04 | 4.27907E-08 | -2.69545E-11 | -2.73292E-13 |
| 5 | 0.5876 | 1.51633 | 5.65029E-04 | 1.95324E-06 | 1.63007E-09 | 3.22708E-11 |
| 5 | 0.4358 | 1.52621 | 5.35259E-04 | 1.88101E-06 | 3.48922E-09 | 2.96608E-11 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 4 | 0.5876 | N00 | 1.60311 |
| 4 | 0.5876 | N01 | 5.0774E-03 |
| 4 | 0.5876 | N02 | -3.02946E-04 |
| 4 | 0.5876 | N03 | 2.20784E-05 |
| 4 | 0.4358 | N00 | 1.61539 |
| 4 | 0.4358 | N01 | 3.10865E-03 |
| 4 | 0.4358 | N02 | -3.0677E-04 |
| 4 | 0.4358 | N03 | -3.15046E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.5 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 178 | mm | 0.5 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 249 | mm | 0.5 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading prints 2ω = 15.4° - 6.3°. The image sizes of the other examples show that these are
  the half angles.
- The index 1.51633 of the last lens is printed in the row of surface 13, which has no thickness. It
  belongs to surface 12.
- In table 4-3 the end of the last lines is mixed up. The line of N6 at the d line has "-3.15046 x
  -6", which belongs to N4 at the g line; its own two last numbers, 1.63007 x 10^-9 and 3.22708 x
  10^-11, stand at the end of the table.
- Axis light is less sharp here than in the other examples: 5 to 15 waves of path difference at full
  aperture. A misprint in one of the gradients is possible.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
