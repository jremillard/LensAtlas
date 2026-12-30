# Illumination system for a micromirror projector, 4 elements, f/3

- lens: US6583940B2/embodiment-2-illumination
- source: US6583940B2
- example: Illumination system of embodiment 2 in text.md
- type: illumination system
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -98.409
- wavelength_um: 0.5876
- reading: AI

## Description

An illumination system by Minolta Co., Ltd. from the patent "Projection system". It has 4 elements
and 1 aspheric surface. The focal length is -98.409 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 12.77 from surface 1.
- Stop: surface 7.
- Aperture: 24.4 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8 | 1.52307 / 58.57 | element 1 |
| 2 | -14.186 | 0 | air | asphere |
| 3 | infinity | 14 | air | stop S1, 21.4 mm |
| 4 | 273.434 | 1.8 | 1.7552 / 27.53 | element 2 |
| 5 | 22.1 | 12.4 | 1.62041 / 60.34 | element 3 |
| 6 | -28.106 | 0 | air |  |
| 7 | infinity | 90 | air | stop |
| 8 | infinity | 0 | air | stop S2, 30.6 mm |
| 9 | 42.2 | 5.5 | 1.62041 / 60.34 | element 4 |
| 10 | infinity | 19.207 | 1.5168 / 64.2 | plate |
| 11 | infinity | 19.601 | 1.5168 / 64.2 | plate |
| 12 | infinity | 3.404 | air |  |
| 13 | infinity | 2.827 | 1.47069 / 67.39 | plate |
| 14 | infinity | -0.03392522 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.5 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| exit_pupil | distance from the image of the stop, seen from the micromirror side, to the last surface |  | 243 | mm | 1.3 | printed | Illumination optical system of embodiment 2 in text.md (Xa) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The system throws an enlarged picture of a small light source (the end of the light guide) on the
  micromirror chip behind its cover glass, surfaces 13 and 14.
- The patent does not print the distance of the light source. 12.77 mm in front of surface 1 puts
  its image on the last surface, about 3 times enlarged.
- The micromirror chip lies on the last surface, which is the end of the printed table.
- The calculated exit pupil is 244.2 mm away, the patent prints 243 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
