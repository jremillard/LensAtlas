# Zoom lens with gradient glass, example 9

- lens: US5054898A/example-9
- source: US5054898A
- example: Example 9
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera. Five of its seven lenses are made of gradient glass, whose index
changes with the distance from the axis or along it. The table is scaled to a focal length of 100 at
the wide end. From Canon.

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
| 1 | 100 | 4.5 | 16.1 | 0.3965 | 20.9019 | 49.6995 |
| 2 | 170 | 4.5 | not given | 56.4888 | 12.926 | 49.6715 |
| 3 | 278 | 4.5 | 5.925 | 87.6192 | 0.6204 | 49.6199 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.143 | 6.75 | gradient 1 |  |
| 2 | -381.19 | d2 | air |  |
| 3 | 1873.49 | 12.43 | gradient 2 |  |
| 4 | -243.701 | d4 | air |  |
| 5 | 209.766 | 7.3 | gradient 3 |  |
| 6 | -70.641 | 0.13 | air |  |
| 7 | 31.505 | 7.06 | gradient 4 |  |
| 8 | -68.007 | 2 | 1.72151/29.2 |  |
| 9 | 380.464 | 30.42 | air |  |
| 10 | -123.304 | 2.47 | gradient 5 |  |
| 11 | -131.447 | 18.28 | air |  |
| 12 | -31.934 | 2.67 | 1.51633/64.1 |  |
| 13 | -103.18 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60311 | -9.45773E-06 | -1.2009E-09 | -2.87995E-13 | -2.28699E-15 |
| 1 | 0.4358 | 1.61539 | -1.33548E-06 | 6.22841E-09 | -5.76193E-12 | -1.3298E-14 |
| 2 | 0.5876 | 1.51633 | 1.08705E-03 | 1.83549E-07 | 1.26698E-10 | -1.79115E-13 |
| 2 | 0.4358 | 1.52621 | 1.08993E-03 | 1.7481E-07 | 1.11349E-10 | -1.79676E-13 |
| 3 | 0.5876 | 1.60311 | 1.18829E-04 | 1.53801E-07 | 1.57096E-10 | 2.86113E-13 |
| 3 | 0.4358 | 1.61539 | 1.41201E-04 | 2.02562E-07 | 1.5361E-10 | 4.65397E-13 |
| 5 | 0.5876 | 1.51633 | 5.60086E-04 | 2.14806E-06 | 1.59387E-09 | -1.00448E-11 |
| 5 | 0.4358 | 1.52621 | 5.21233E-04 | 2.10216E-06 | 1.50194E-09 | -1.04996E-11 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 4 | 0.5876 | N00 | 1.60311 |
| 4 | 0.5876 | N01 | -7.67307E-03 |
| 4 | 0.5876 | N02 | 3.03885E-04 |
| 4 | 0.5876 | N03 | -4.85189E-05 |
| 4 | 0.4358 | N00 | 1.61539 |
| 4 | 0.4358 | N01 | -7.51317E-03 |
| 4 | 0.4358 | N02 | 3.08785E-04 |
| 4 | 0.4358 | N03 | -4.83811E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 170 | mm | 0.68 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 278 | mm | 1.11 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N2 of the sixth glass at the d line as 2.14806 x 10^-4. At the g line it is
  2.10216 x 10^-6. With 2.14806 x 10^-6 the light comes together, so this is used.
- Lengths are for a focal length of 100 at the short end, as in the patent.
- For the lens graded along the axis the distance counts from its front vertex, as in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
