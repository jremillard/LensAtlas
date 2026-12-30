# Scanning confocal lens for an endoscope, NA 0.75, embodiment 1

- lens: US6617570B2/embodiment-1
- source: US6617570B2
- example: Table 1, in text.md
- type: miniature microscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- numerical_aperture: 0.75
- wavelength_um: 0.4
- reading: AI

## Description

A lens of 1 mm size for a confocal microscope at the tip of an endoscope, by Olympus. It images the
end of an optical fiber into living tissue behind a cover glass. Lens and fiber swing together
around a point 10 mm in front of the cover glass, whose inner side is a sphere around that point.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 400 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 4.644261 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.09554.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.54882 | 0.643184 | 1.85593 | asphere |
| 2 | -1.2552 | 0.110668 | air | asphere |
| 3 | -10 | 0.3 | 1.53033 | cover glass |
| 4 | infinity | 0.012612 | 1.34368 | water of the tissue |

The number in the material column is the index at 400 nm.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.971934 | 1.03053E-01 | 4.66166E-01 | -2.6175E+00 | 0 |
| 2 | 0 | 1.45293E+00 | -5.31206E+00 | 7.67565E+00 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from the last surface to the image |  | 0.012612 | mm | 0.001 | printed | Table 1 |

## Printed but not compared

- Wavefront errors at the scan angles 0 to 1.5 degrees: see [text.md](../text.md).

## Notes

- The patent prints index and Abbe number at the d line: 1.81474/37.03, 1.51630/64.10,
  1.33304/55.79. The index at 400 nm was calculated from them, with the partial dispersion of usual
  glasses. With it the image falls within 0.001 mm of the printed place; with the d line it would be
  0.03 to 0.04 mm off.
- Aperture: the numerical aperture on the side of the tissue is printed. The one at the fiber is
  this times the magnification.
- Only the point on the axis is used. The picture is made by swinging the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
