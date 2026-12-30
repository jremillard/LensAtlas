# Objective lens for optical discs with a cemented color corrector, 3.29 mm, NA 0.55

- lens: US5629799A/example-4b
- source: US5629799A
- example: Example 4B in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- wavelength_um: 0.633
- reading: AI

## Description

A lens by Asahi Optical that focuses laser light through the cover of an optical disc. A cemented
pair with almost no power in front corrects the colors. The focal length is 3.29 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 633 nm, as the patent prints it. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 3.619.
- Half field: 0.85 degrees.
- Image plane: on the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.73541 / 27.8 |  |
| 2 | 2.28 | 2 | 1.73804 / 52.7 | asphere |
| 3 | infinity | 5 | air |  |
| 4 | 2.18 | 2.25 | 1.54151 / 55.6 | asphere |
| 5 | -6.25 | 1.332 | air | asphere |
| 6 | infinity | 1.2 | 1.58156 / 29.9 | disc |
| 7 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.6 | 0 | 0 | 0 | 0 |
| 4 | -0.3265 | -2.263E-03 | -5.014E-04 | -7.162E-06 | -3.194E-05 |
| 5 | 0 | 1.67E-02 | -5.08E-03 | 8E-04 | -4.848E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of surfaces 1 to 5 |  | 3.29 | mm | 0.018 | printed | Table 11B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance between corrector and objective is free, the light is parallel there. 5 mm is used
  here.
- The K of surface 2 is printed as +0.6000. Used here: -0.6. As printed the edge ray of the printed
  aperture misses this surface, and the focus runs away toward the edge; with -0.6 the light is
  sharp to 0.001 mm.
- The terms A4 of surface 4 are printed as -0.2265 x 10^-2 in table 10B and -0.2263 x 10^-2 in table
  12B, for the same lens. It makes no difference.
- With the corrector the focal length comes out as 3.306 mm; the printed 3.29 mm is that of the
  objective alone.
- The table was read by an AI from the text of the patent and traced before it was taken.
