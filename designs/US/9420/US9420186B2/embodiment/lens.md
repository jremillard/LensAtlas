# Eyepiece for an electronic viewfinder, 5 elements, 32 mm

- lens: US9420186B2/embodiment
- source: US9420186B2
- example: Embodiment, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder by Sony from the patent "Finder optical system and image
capturing apparatus". It has 5 elements with 2 aspheric surfaces. The focal length is 32 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Field: image heights up to 9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 28.1 | air | stop |
| 2 | -16.38 | 2 | 1.673 / 32.20 |  |
| 3 | -40.04 | 0.5 | air |  |
| 4 | 100.6 | 10 | 1.487 / 70.45 |  |
| 5 | -29.1 | 0.5 | air |  |
| 6 | 199.096 | 9.7 | 1.531 / 55.80 | asphere |
| 7 | -28.701 | 2.5 | air | asphere |
| 8 | 26.85 | 10.8 | 1.773 / 49.62 |  |
| 9 | -76.8 | 3.5 | 1.698 / 30.05 |  |
| 10 | 16.1 | 19.2 | air |  |
| 11 | infinity | 1 | 1.516 / 64.20 | plane plate |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -6.18E-06 | -1.73E-09 | -1.14E-11 |
| 7 | 0 | 8.09E-06 | -7.99E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.128 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- As in the patent, the light goes from the eye to the display, so the display is the picture. The
  stop is the pupil of the eye. The display touches the back of the cover glass.
- The remarks of the patent call surfaces 7 and 8 "bioconcave" and "bioconvex" in exchanged order;
  the radii and the text about L4 and L5 agree.
- The table was read by an AI from the text of the patent and traced before it was taken.
