# Compact two-group zoom lens with gradient glass in the front group, embodiment 5

- lens: US4963010A/embodiment-5
- source: US4963010A
- example: Embodiment 5
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a compact camera, with only two groups. The front group has only two lenses, both of
gradient glass, with the stop between them. From Olympus.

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
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 1 | 4.6 | 30.95 | 0.382 | 0.241547 |
| 2 | 1.373 | not given | not given | 0.213 | 0.656448 |
| 3 | 1.886 | 5.7 | 17.65 | 0.089 | 1.23139 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0847 | 0.0748 | gradient 1 |  |
| 2 | 2.4803 | 0.1085 | air |  |
| 3 | infinity | 0.0993 | air | stop |
| 4 | -3.2703 | 0.0191 | 1.64769/33.80 |  |
| 5 | 3.2335 | 0.0834 | 1.65160/58.52 |  |
| 6 | -0.4281 | d6 | air | asphere |
| 7 | -0.622 | 0.0933 | 1.57135/52.92 | asphere |
| 8 | -0.4927 | 0.1299 | air |  |
| 9 | -0.35 | 0.0306 | 1.74100/52.68 |  |
| 10 | -1.2053 | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 5.3557E-01 | 1.4714E+00 | 4.684E-01 | 5.1781E-02 |
| 7 | 0 | 1.3754E+00 | 9.917E+00 | 7.2187E+01 | -1.1705E+02 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.60342 | -8.7771E-01 | 2.3293E+01 | 2.1113E+02 |
| 1 | 0.4861 | 1.61471 | -8.6452E-01 | 2.3049E+01 | 2.2307E+02 |
| 1 | 0.6563 | 1.59883 | -8.8307E-01 | 2.3392E+01 | 2.0628E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 1.373 | mm | 0.00549 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 1.886 | mm | 0.00754 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 10 as 1.2053. With it the printed focal lengths do not
  follow. The other four embodiments have a negative radius here. With -1.2053 they do, so this is
  taken for a misprint and corrected here.
- The patent gives all lengths for a focal length of 1 at the short end.
- The table was read by an AI from the text of the patent and traced before it was taken.
