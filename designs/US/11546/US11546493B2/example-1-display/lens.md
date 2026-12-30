# Viewfinder with a display, 6 elements, 21.44 mm

- lens: US11546493B2/example-1-display
- source: US11546493B2
- example: Example 1, display optical system, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 21.44
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder path that shows a display to the eye from the patent "Finder and imaging device" by
FUJIFILM Corporation. It has 6 lens elements. It is one of the two light paths of a hybrid camera
viewfinder: a prism mirrors the picture of a small display into the eyepiece. The last two lenses
are shared with the direct view.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 22.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop,
  the pupil of the eye.
- Field: object heights up to 5.96.
- No image: the light leaves at +2, -1 and -4 diopters, as if from a point (minus) or toward a point
  (plus) at 0.5 m behind it; 1 m in front of the eye; 0.25 m in front of the eye. The last surface
  is the pupil of the eye.

| position | d15 | d17 |
|---|---|---|
| 1 | 2.758 | 0.402 |
| 2 | 1.6 | 1.56 |
| 3 | 0.442 | 2.718 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.51680/64.20 | cover of the display, plane-parallel plate |
| 2 | infinity | 4.3 | air |  |
| 3 | infinity | 0.5 | 1.49023/57.49 | cover glass, plane-parallel plate |
| 4 | infinity | 0.24 | air |  |
| 5 | 44.3373 | 2.28 | 2.00100/29.13 |  |
| 6 | -44.3373 | 2.09 | air |  |
| 7 | -10.4733 | 1.07 | 1.98613/16.48 |  |
| 8 | infinity | 0.25 | air |  |
| 9 | -125.2258 | 3.44 | 1.90525/35.04 |  |
| 10 | -14.2661 | 0.14 | air |  |
| 11 | infinity | 8.5 | 1.79952/42.22 | half of the prism that joins the two light paths |
| 12 | infinity | 7.5 | 1.79952/42.22 | half of the prism that joins the two light paths |
| 13 | infinity | 0.15 | air |  |
| 14 | 67.3216 | 0.58 | 1.98613/16.48 |  |
| 15 | 29.218 | d15 | air |  |
| 16 | 25.7876 | 3.66 | 1.95375/32.32 |  |
| 17 | -33.3649 | d17 | air |  |
| 18 | 14.3772 | 1 | 1.53389/55.98 | asphere |
| 19 | 10.493 | 1.3 | air | asphere |
| 20 | infinity | 1 | 1.49100/57.58 | cover glass, plane-parallel plate |
| 21 | infinity | 15 | air |  |
| 22 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 18 | 0 | -4.8949584E-04 | -1.5767401E-05 | 8.7483941E-07 | -1.9593181E-08 | 1.9633465E-10 | -1.2145846E-12 | 4.0950783E-14 | -8.2205764E-16 | 4.9128065E-18 |
| 19 | 0 | -5.0189826E-04 | -2.53965E-05 | 1.413682E-06 | -2.7436206E-08 | -2.0846641E-10 | 1.922081E-11 | -3.3544294E-13 | 2.3195722E-15 | -4.7719756E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | 2 | 1/m | 0.55 | printed | tables of the display optical system of Example 1 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -1 | 1/m | 0.55 | printed | tables of the display optical system of Example 1 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | -4 | 1/m | 0.55 | printed | tables of the display optical system of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object is the display, on surface 1. Its size is not printed. The real ray that passes the
  center of the pupil at 15.8 degrees, half of the apparent field of view of the direct path, comes
  from the height 5.96 mm at -1 diopter; that is used for the field.
- Diopters: in all examples the table gives about 2.4, -0.9 and -4.3 where +2, -1 and -4 are
  printed. The patent does not say how it counts them. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
