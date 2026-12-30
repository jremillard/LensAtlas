# Zoom lens with gradient glass, large zoom range, embodiment 8

- lens: US5117309A/embodiment-8
- source: US5117309A
- example: Embodiment 8
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens with a large zoom range for compact and video cameras. One or two lenses are made of
gradient glass. The index and the dispersion change together with the distance from the axis, so a
single lens can be free of color and no pair of lenses with opposite power is needed. From Olympus.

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
- Stop: surface 10.
- Aperture: see the table.
- Field: not given in the text.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d9 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 2.4 | 0.201 | 10.444 | 6.99827 |
| 2 | 60.5 | not given | 5.537 | 1.868 | 5.068 | 22.4629 |
| 3 | 101.15 | 6.73 | 8.567 | 2.894 | 1.25 | 46.9665 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.5219 | 1.0763 | 1.83481/42.72 |  |
| 2 | 19.5967 | 2.5678 | 1.69680/55.52 |  |
| 3 | 50.689 | 0.12 | air |  |
| 4 | 14.7278 | 2.5002 | 1.61700/62.79 |  |
| 5 | 30.3624 | d5 | air |  |
| 6 | -19.7109 | 1.3591 | 1.76200/40.10 |  |
| 7 | 297.8886 | 0.15 | air |  |
| 8 | 29.5656 | 3.5728 | 1.65160/58.52 |  |
| 9 | -21.2386 | d9 | air |  |
| 10 | infinity | 1.5728 | air | stop |
| 11 | -15.3925 | 1.749 | 1.76200/40.10 |  |
| 12 | -35.6443 | 0.8757 | air |  |
| 13 | 51.8051 | 3.6074 | 1.61700/62.79 |  |
| 14 | -17.8806 | d14 | air | asphere |
| 15 | -21.0167 | 1.0001 | gradient 1 |  |
| 16 | -168.1433 | 3.8 | air |  |
| 17 | -12.2088 | 1.0001 | gradient 2 |  |
| 18 | -21.95 | d18 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 6.6132E-05 | 4.1992E-07 | -6.2935E-09 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.741 | -4.1486E-04 | -5.254E-06 | 1.2416E-08 |
| 1 | 0.4861 | 1.7508 | -6.4798E-04 | -8.07E-07 | -1.3768E-08 |
| 1 | 0.6563 | 1.73673 | -3.1495E-04 | -7.1599E-06 | 2.3638E-08 |
| 2 | 0.5876 | 1.6968 | -4.2632E-04 | -4.9684E-06 | 2.8384E-08 |
| 2 | 0.4861 | 1.70552 | -4.4309E-04 | -4.2485E-06 | 2.2333E-08 |
| 2 | 0.6563 | 1.69297 | -4.1913E-04 | -5.2769E-06 | 3.0977E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.15 | mm | 0.405 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
