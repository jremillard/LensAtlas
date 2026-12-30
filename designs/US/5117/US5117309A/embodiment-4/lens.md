# Zoom lens with gradient glass, large zoom range, embodiment 4

- lens: US5117309A/embodiment-4
- source: US5117309A
- example: Embodiment 4
- type: zoom lens
- elements: 13
- surfaces: sphere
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
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 13.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.9 | 25.29 | 0.757 | 0.764 | 21.35 |
| 2 | 22.2 | 2.9 | not given | 12.423 | 3.019 | 7.43 |
| 3 | 52.36 | 2.9 | 4.45 | 20.229 | 0.938 | 1.704 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.2536 | 1 | 1.84666/23.78 |  |
| 2 | 29.4865 | 0.2009 | air |  |
| 3 | 28.8861 | 4.0197 | 1.77250/49.66 |  |
| 4 | -540.931 | 0.15 | air |  |
| 5 | 28.5502 | 2.5294 | 1.69680/55.52 |  |
| 6 | 59.3789 | d6 | air |  |
| 7 | 32.8176 | 1 | 1.74100/52.68 |  |
| 8 | 10.7269 | 2.1 | air |  |
| 9 | -14.1161 | 2.002 | gradient 1 |  |
| 10 | 15.7201 | d10 | air |  |
| 11 | 39.0776 | 1.7004 | 1.85026/32.28 |  |
| 12 | -41.663 | d12 | air |  |
| 13 | infinity | 0.2698 | air | stop |
| 14 | 11.7901 | 1.7829 | 1.77250/49.66 |  |
| 15 | 60.4302 | 3.9457 | air |  |
| 16 | 26.4126 | 1.738 | 1.77250/49.66 |  |
| 17 | -12.6041 | 0.5 | air |  |
| 18 | -9.4095 | 0.8077 | 1.84666/23.78 |  |
| 19 | 73.5786 | 8.6518 | air |  |
| 20 | 15.9219 | 0.8007 | 1.79952/42.24 |  |
| 21 | 7.8693 | 1.5016 | air |  |
| 22 | 10.5189 | 1.9077 | 1.78590/44.18 |  |
| 23 | -62.6702 | 5 | air |  |
| 24 | infinity | 5.1 | 1.54771/62.83 |  |
| 25 | infinity | 1.21 | air |  |
| 26 | infinity | 0.6 | 1.48749/70.20 |  |
| 27 | infinity | 0.009868458 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7859 | -1.3217E-03 | -5.2999E-07 |
| 1 | 0.4861 | 1.79837 | -1.4244E-03 | -5.67E-07 |
| 1 | 0.6563 | 1.78059 | -1.2776E-03 | -5.1401E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | table of the variable spaces |
| f_2 | focal length | position 2 | 22.2 | mm | 0.0888 | printed | table of the variable spaces |
| f_3 | focal length | position 3 | 52.36 | mm | 0.209 | printed | table of the variable spaces |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
