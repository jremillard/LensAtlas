# Viewfinder with a display, 6 elements, 21.62 mm

- lens: US11546493B2/example-4-display
- source: US11546493B2
- example: Example 4, display optical system, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 21.62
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
- Field: object heights up to 5.97.
- No image: the light leaves at +2, -1 and -4 diopters, as if from a point (minus) or toward a point
  (plus) at 0.5 m behind it; 1 m in front of the eye; 0.25 m in front of the eye. The last surface
  is the pupil of the eye.

| position | d15 | d17 |
|---|---|---|
| 1 | 2.5979 | 0.3903 |
| 2 | 1.481 | 1.5072 |
| 3 | 0.3642 | 2.6241 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.51680/64.20 | cover of the display, plane-parallel plate |
| 2 | infinity | 4.3 | air |  |
| 3 | infinity | 0.5 | 1.49023/57.49 | cover glass, plane-parallel plate |
| 4 | infinity | 0.5 | air |  |
| 5 | -51.028 | 2.3335 | 2.00331/28.32 |  |
| 6 | -15.882 | 1.1874 | air |  |
| 7 | -10.3339 | 0.5311 | 1.95906/17.47 |  |
| 8 | 120.4839 | 0.2946 | air |  |
| 9 | -1408.5216 | 4.8587 | 2.00331/28.32 |  |
| 10 | -15.3145 | 0.17 | air |  |
| 11 | infinity | 8.645 | 1.70155/41.14 | half of the prism that joins the two light paths |
| 12 | infinity | 7.645 | 1.70155/41.14 | half of the prism that joins the two light paths |
| 13 | infinity | 0.0687 | air |  |
| 14 | -4622.88 | 0.6916 | 1.89286/20.36 |  |
| 15 | 31.7097 | d15 | air |  |
| 16 | 23.6366 | 3.906 | 1.95375/32.32 |  |
| 17 | -33.4635 | d17 | air |  |
| 18 | -28.3764 | 0.5699 | 1.63351/23.63 | asphere |
| 19 | -62.9653 | 0.3658 | air | asphere |
| 20 | infinity | 1 | 1.51680/64.20 | cover glass, plane-parallel plate |
| 21 | infinity | 17.5 | air |  |
| 22 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 4.8899136E-04 | -6.7717564E-06 | 4.7236905E-08 | -1.4832593E-10 |
| 19 | 0 | 5.272474E-04 | -6.6372869E-06 | 4.6529961E-08 | -1.2235504E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | 2 | 1/m | 0.55 | printed | tables of the display optical system of Example 4 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -1 | 1/m | 0.55 | printed | tables of the display optical system of Example 4 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | -4 | 1/m | 0.55 | printed | tables of the display optical system of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object is the display, on surface 1. Its size is not printed. The real ray that passes the
  center of the pupil at 15.78 degrees, half of the apparent field of view of the direct path, comes
  from the height 5.97 mm at -1 diopter; that is used for the field.
- Diopters: in all examples the table gives about 2.4, -0.9 and -4.3 where +2, -1 and -4 are
  printed. The patent does not say how it counts them. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
