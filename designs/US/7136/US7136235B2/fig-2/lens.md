# Infrared lens with a sharp center, 100 mm, relay with a fourth part

- lens: US7136235B2/fig-2
- source: US7136235B2
- example: Lens of FIG. 2, in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere, even asphere
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 4.5
- reading: AI

## Description

An infrared lens by Thales for 4 to 5 µm. It draws the center of the picture large and the edge
small, on purpose, like the human eye. A computer stretches the picture straight again. The focal
length is 100 mm in the center and 40 mm at the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: not given. Use 28. No expected value depends on it.
- Half field: 5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.889 | 5.454 | 2.6196 | IG4 |
| 2 | infinity | 4.253 | air |  |
| 3 | -156.68 | 1.909 | 2.24955 | zinc sulfide |
| 4 | 62.019 | 31.884 | air | asphere |
| 5 | 13.985 | 1.909 | 4.02 | germanium |
| 6 | 7.064 | 8.539 | air | asphere |
| 7 | -16.094 | 2.136 | 4.02 | germanium, asphere |
| 8 | -10.238 | 8.895 | air |  |
| 9 | 48.635 | 1.818 | 3.4275 | silicon |
| 10 | -48.635 | 2.591 | air |  |
| 11 | infinity | 0.923 | 3.4275 | silicon |
| 12 | infinity | 0.508 | air |  |
| 13 | infinity | 5.793 | air | stop, cold shield of the detector |
| 14 | 36.36 | 1.909 | 4.02 | germanium, asphere |
| 15 | infinity | 2.524 | air |  |
| 16 | infinity | 0 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 2.01673E-06 | 3.0817E-09 | 2.76137E-11 |
| 6 | 0 | -8.31031E-04 | -7.42175E-07 | 0 |
| 7 | 3.455575 | -1.93918E-04 | 1.68672E-06 | 0 |
| 14 | 0 | 8.52164E-04 | -1.95061E-05 | 1.83245E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length on the axis |  | 100 | mm | 1 | printed | text to FIG. 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length calculated from the table is 100.31 mm; the light on the axis comes together
  +0.018 mm from the last plane.
- A first image lies inside the lens; the focal length counts as negative in the usual sign rule.
- The table was read by an AI from the text of the patent and traced before it was taken.
