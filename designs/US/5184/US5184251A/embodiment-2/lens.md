# Zoom lens with gradient glass in several groups, embodiment 2

- lens: US5184251A/embodiment-2
- source: US5184251A
- example: Embodiment 2
- type: zoom lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a 35 mm camera in which most lenses are thick lenses of gradient glass; each group
can then be a single lens. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d5 | d7 | d9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38 | 4 | 30.15 | 26.148 | 8.958 | 10.838 | 24.358 | 8.24908 |
| 2 | 60 | not given | not given | 9.987 | 8.115 | 11.76 | 12.085 | 35.1268 |
| 3 | 105 | 6.7 | 11.65 | 1.607 | 2.104 | 7.766 | 0.5 | 93.4579 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.9149 | 9.5118 | gradient 1 |  |
| 2 | 54.292 | d2 | air |  |
| 3 | 76.7109 | 9.1037 | gradient 2 |  |
| 4 | 119.0822 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -34.123 | 10.9455 | gradient 3 |  |
| 7 | -61.6619 | d7 | air |  |
| 8 | -683.7368 | 6.7358 | gradient 4 |  |
| 9 | -401.5592 | d9 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.6516 | 1.3932E-04 | -9.8024E-08 |
| 1 | 0.4861 | 1.65934 | 1.3813E-04 | -9.8093E-08 |
| 1 | 0.6563 | 1.64821 | 1.3982E-04 | -9.7995E-08 |
| 2 | 0.5876 | 1.72 | -1.7244E-04 | 6.8693E-07 |
| 2 | 0.4861 | 1.73001 | -1.7348E-04 | 6.8741E-07 |
| 2 | 0.6563 | 1.71568 | -1.7199E-04 | 6.8672E-07 |
| 3 | 0.5876 | 1.72 | -1.6702E-03 | 6.7145E-07 |
| 3 | 0.4861 | 1.73001 | -1.6739E-03 | 6.7192E-07 |
| 3 | 0.6563 | 1.71568 | -1.6686E-03 | 6.7125E-07 |
| 4 | 0.5876 | 1.6516 | 1.4453E-03 | -2.7113E-07 |
| 4 | 0.4861 | 1.65934 | 1.4453E-03 | -2.7132E-07 |
| 4 | 0.6563 | 1.64821 | 1.4453E-03 | -2.7105E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 60 | mm | 0.24 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
