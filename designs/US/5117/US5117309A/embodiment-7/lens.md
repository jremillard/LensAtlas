# Zoom lens with gradient glass, large zoom range, embodiment 7

- lens: US5117309A/embodiment-7
- source: US5117309A
- example: Embodiment 7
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

| position | focal length | F-number | d5 | d14 | d18 |
|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 2.806 | 9.943 | 6.9984 |
| 2 | 60.5 | not given | 13.521 | 4.871 | 19.5821 |
| 3 | 101.14 | 6.73 | 17.534 | 1.2 | 43.0096 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.7977 | 1.3643 | 1.83481/42.72 |  |
| 2 | 18.1719 | 3.4 | 1.65160/58.52 |  |
| 3 | 49.7203 | 0.1612 | air |  |
| 4 | 18.3552 | 3.0325 | 1.56873/63.16 |  |
| 5 | 49.0742 | d5 | air |  |
| 6 | -21.1415 | 1.0043 | 1.77250/49.66 |  |
| 7 | -135.7722 | 0.7149 | air |  |
| 8 | 43.2708 | 1.2 | 1.84666/23.78 |  |
| 9 | 274.2955 | 0.7877 | air |  |
| 10 | infinity | 1.6827 | air | stop |
| 11 | 45.9782 | 2.0003 | 1.56016/60.30 |  |
| 12 | -27.8406 | 0.7085 | air | asphere |
| 13 | -18.0613 | 4.5446 | gradient 1 |  |
| 14 | -14.4703 | d14 | air |  |
| 15 | -219.7265 | 3.1676 | gradient 2 |  |
| 16 | -339.1042 | 4.6823 | air |  |
| 17 | -12.8823 | 1.8007 | 1.77250/49.66 |  |
| 18 | -40.5586 | d18 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 6.3614E-05 | 5.7094E-07 | -4.3557E-09 | 4.0901E-11 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 |
|---|---|---|---|---|---|
| 1 | 0.5876 | 1.7725 | -2.4592E-04 | 4.2195E-06 | -6.2409E-09 |
| 1 | 0.4861 | 1.78336 | -1.5649E-04 | 4.1925E-06 | -4.1301E-09 |
| 1 | 0.6563 | 1.7678 | -2.8425E-04 | 4.2311E-06 | -7.1455E-09 |
| 2 | 0.5876 | 1.78472 | 1.6482E-03 | -9.566E-06 | -1.559E-08 |
| 2 | 0.4861 | 1.80649 | 1.5551E-03 | -9.2837E-06 | -1.6842E-08 |
| 2 | 0.6563 | 1.77596 | 1.6881E-03 | -9.687E-06 | -1.5053E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 101.14 | mm | 0.405 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
