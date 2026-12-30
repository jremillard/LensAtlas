# Zoom lens for compact cameras with gradient glass, embodiment 12

- lens: US4883346A/embodiment-12
- source: US4883346A
- example: Embodiment 12
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with two groups for a compact 35 mm camera. The rear group has negative power and stands
close to the film, which keeps the camera flat. Lenses of gradient glass whose index changes with
the distance from the axis share the work of the rear group and take away its distortion. The back
focal length at the short end is printed as well. From Olympus.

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
- Stop: surface 7.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d11 |
|---|---|---|---|---|
| 1 | 36 | 3.6 | 15.531 | 6.99942 |
| 2 | 68 | 6.7 | 1.8 | 45.9145 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.9856 | 1.2 | 1.72916/54.68 |  |
| 2 | 17.6127 | 1.903 | air |  |
| 3 | -21.4312 | 1.0015 | 1.80518/25.43 |  |
| 4 | -76.9546 | 2.4179 | air |  |
| 5 | -253.3866 | 2.4765 | gradient 1 |  |
| 6 | -18.0128 | 0.4133 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -25.2956 | 2.2281 | 1.80440/39.58 |  |
| 9 | -17.4603 | 3.7932 | air | asphere |
| 10 | -12.0742 | 2.036 | 1.77250/49.66 |  |
| 11 | -42.7128 | d11 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -2.4361E-05 | 1.0643E-07 | -3.2755E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.62299 | -1.6238E-03 | 2.3682E-07 |
| 1 | 0.4861 | 1.63045 | -1.6559E-03 | 5.2072E-08 |
| 1 | 0.6563 | 1.61974 | -1.61E-03 | 3.16E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | table of the variable spaces |
| bf_1 | back focal length | position 1 | 7 | mm | 0.05 | printed | f_BW in the heading of embodiment 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 10 as 12.0742. With it the printed focal lengths do not
  follow. With -12.0742 they do, so this is taken for a misprint and corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
