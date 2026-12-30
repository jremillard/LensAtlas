# Infrared lens with a sharp center, 100 mm, with a diffractive surface

- lens: US7136235B2/fig-3
- source: US7136235B2
- example: Lens of FIG. 3, in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 4.5
- reading: AI

## Description

An infrared lens by Thales for 4 to 5 µm. It draws the center of the picture large and the edge
small, on purpose, like the human eye. A computer stretches the picture straight again. The focal
length is 100 mm in the center and 50 mm at the edge. Grooves on the first lens correct the colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive terms C2, C4, C6 are the light path in mm that the grooves add: C2 y² + C4 y⁴ + C6
  y⁶, with y in mm. A negative C2 focuses. The refraction-only focal length of this table is
  therefore different.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: not given. Use 28. No expected value depends on it.
- Half field: 5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.349 | 5.888 | 2.24955 | zinc sulfide |
| 2 | -360.09 | 6.156 | air | asphere |
| 3 | 303.52 | 2.386 | 4.02 | germanium |
| 4 | 71.483 | 29.238 | air |  |
| 5 | 20.661 | 2.273 | 4.02 | germanium |
| 6 | 15.393 | 8.482 | air | asphere |
| 7 | -168.65 | 2.711 | 4.02 | germanium, asphere |
| 8 | -19.033 | 7.73 | air |  |
| 9 | 48.757 | 2.305 | 3.4275 | silicon |
| 10 | -48.757 | 3.194 | air |  |
| 11 | infinity | 1.154 | 3.4275 | silicon |
| 12 | infinity | 0.635 | air |  |
| 13 | infinity | 7.242 | air | stop, cold shield of the detector |
| 14 | 51.653 | 2.273 | 4.02 | germanium, asphere |
| 15 | infinity | 3.153 | air |  |
| 16 | infinity | 0 | air |  |

Materials are given by their refractive index.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 3.5754E-06 | -1.72862E-09 | 0 |
| 6 | 0 | -1.63224E-04 | 2.98651E-06 | 0 |
| 7 | 0 | -3.94246E-04 | 2.1323E-06 | 0 |
| 14 | 0 | 5.33796E-04 | -9.2347E-06 | 7.00749E-08 |

Diffractive terms, in mm of light path at 4.5 µm:

| surface | C2 |
|---|---|
| 2 | -0.000346495 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance of the image from surface 15 |  | 3.153 | mm | 0.1 | printed | text to FIG. 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length calculated from the table is 100.14 mm; the light on the axis comes together
  +0.019 mm from the last plane.
- A first image lies inside the lens; the focal length counts as negative in the usual sign rule.
- The grooves were read as a light path of 0.346495E-03 y² at the design wavelength of 4.5 µm. Only
  this reading gives 100 mm and puts the image on the last plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
