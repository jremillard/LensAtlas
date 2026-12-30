# Infrared lens with a sharp center, 100 mm, first example

- lens: US7136235B2/fig-1
- source: US7136235B2
- example: Lens of FIG. 1, in text.md
- type: infrared lens
- elements: 8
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
length is 100 mm in the center and 50 mm at the edge.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: not given. Use 28. No expected value depends on it.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.605 | 6.25 | 2.6196 | IG4 |
| 2 | -138.61 | 13.134 | air | asphere |
| 3 | -74.259 | 2.273 | 2.24955 | zinc sulfide |
| 4 | 74.259 | 19.82 | air |  |
| 5 | 11.004 | 5.876 | 2.6196 | IG4 |
| 6 | 10.606 | 4.857 | air |  |
| 7 | 34.439 | 1.705 | 4.02 | germanium |
| 8 | 5.574 | 2.501 | air | asphere |
| 9 | -46.974 | 4.861 | 3.4275 | silicon |
| 10 | -14.46 | 13.043 | air |  |
| 11 | 18.239 | 2.273 | 4.02 | germanium, asphere |
| 12 | 17.244 | 5.644 | air |  |
| 13 | -63.155 | 2.273 | 3.4275 | silicon |
| 14 | -15.447 | 2.901 | air |  |
| 15 | infinity | 1.155 | 3.4275 | silicon |
| 16 | infinity | 0.635 | air |  |
| 17 | infinity | 12.667 | air | stop, cold shield of the detector |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 1.2111E-06 | -9.82437E-11 | 0 |
| 8 | -6.49903 | 6.11132E-04 | 2.03585E-06 | -1.15887E-07 |
| 11 | 0 | -3.56689E-04 | 1.35698E-06 | -1.58352E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length on the axis |  | 100 | mm | 1 | printed | text to FIG. 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length calculated from the table is 99.91 mm; the light on the axis comes together
  +0.062 mm from the last plane.
- A first image lies inside the lens; the focal length counts as negative in the usual sign rule.
- The table was read by an AI from the text of the patent and traced before it was taken.
