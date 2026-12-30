# Eyepiece for an electronic viewfinder, 3 elements, 16.25 mm

- lens: US12055703B2/example-7
- source: US12055703B2
- example: Example 7, in text.md
- type: viewfinder eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 16.25
- half_field_deg: 17.075
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder from the patent "Observation optical system and image
display apparatus having the same" by CANON KABUSHIKI KAISHA. It has 3 lens elements. One or more of
its lenses are thin Fresnel lenses, which keeps it light. The lenses move together to set the sight
of the user.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 12.
- Aperture: 9 mm diameter at the stop.
- Field: object heights up to 4.99.
- No image: the light leaves at -1, 0 and +1 diopters, as if from a point (minus) or toward a point
  (plus) at 1 m in front of the eye; 1 m behind it. The last surface is the pupil of the eye.

| position | d3 | d9 |
|---|---|---|
| 1 | 2.356 | 1.296 |
| 2 | 2.653 | 1 |
| 3 | 2.888 | 0.765 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.51680/64.2 | 10 | plane-parallel plate |
| 2 | infinity | 4 | air | 10 |  |
| 3 | infinity | d3 | air | 10 |  |
| 4 | 360.5328 | 3.98 | 1.85135/40.1 | 7.15 |  |
| 5 | -10.741 | 3.4941 | air | 7.15 | asphere |
| 6 | -3.9583 | 2.7 | 1.63550/23.9 | 7.25 | asphere |
| 7 | -24.0245 | 1.1973 | air | 8.25 |  |
| 8 | 15.7773 | 1.5013 | 1.53480/55.7 | 8.85 | Fresnel surface, asphere |
| 9 | -8.5918 | d9 | air | 8.85 | Fresnel surface, asphere |
| 10 | infinity | 0.8 | 1.49171/57.4 | 10 | plane-parallel plate |
| 11 | infinity | 19 | air | 10 |  |
| 12 | infinity | 0 | air |  | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.41723E-04 | 8.71566E-07 | 0 | 0 |
| 6 | -1.58996 | -4.43891E-05 | 0 | 0 | 0 |
| 8 | 0 | -2.1638E-04 | 1.23073E-06 | 0 | 0 |
| 9 | -2.37653 | 2.80757E-04 | -6.01656E-06 | 7.36244E-08 | -3.23183E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.25 | mm | 0.065 | printed | data of Example 7 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | data of Example 7 in text.md |
| f_2 | focal length | position 2 | 16.25 | mm | 0.065 | printed | data of Example 7 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | 0 | 1/m | 0.1 | printed | data of Example 7 in text.md |
| f_3 | focal length | position 3 | 16.25 | mm | 0.065 | printed | data of Example 7 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 1 | 1/m | 0.1 | printed | data of Example 7 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object is the display, on surface 1.
- Fresnel surfaces: the slopes are those of the printed curve, but the surface is flat. The height
  of the steps is printed in text.md; the steps themselves are left out here.
- Field: the real ray that passes the center of the pupil at 17.075 degrees, position 1, comes from
  the height 4.98 mm of the display. Its half diagonal is printed as 4.99 mm.
- Diopters at position 2: the table gives 0.11, the patent prints 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
