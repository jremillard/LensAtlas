# Eyepiece for an electronic viewfinder, 2 elements, 21.82 mm

- lens: US12055703B2/example-2
- source: US12055703B2
- example: Example 2, in text.md
- type: viewfinder eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 21.82
- half_field_deg: 13.08
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder from the patent "Observation optical system and image
display apparatus having the same" by CANON KABUSHIKI KAISHA. It has 2 lens elements. One or more of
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
- Stop: surface 11.
- Aperture: 7.5 mm diameter at the stop.
- Field: object heights up to 4.99.
- No image: the light leaves at -1, 0 and +1 diopters, as if from a point (minus) or toward a point
  (plus) at 1 m in front of the eye; 1 m behind it. The last surface is the pupil of the eye.

| position | d4 | d8 |
|---|---|---|
| 1 | 14.036 | 1.619 |
| 2 | 14.469 | 1.185 |
| 3 | 14.997 | 0.657 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.52310/65.0 | 10 | plane-parallel plate |
| 2 | infinity | 1.35 | air | 10 |  |
| 3 | infinity | 0.8 | 1.49171/57.4 | 10 | plane-parallel plate |
| 4 | infinity | d4 | air | 10 |  |
| 5 | -11.2667 | 1.7 | 1.63550/23.9 | 5 | Fresnel surface |
| 6 | -58.1379 | 0.1 | air | 5.35 | Fresnel surface |
| 7 | 15.816 | 3.795 | 1.53160/55.8 | 5.5 | asphere |
| 8 | -10.5072 | d8 | air | 5.5 | asphere |
| 9 | infinity | 0.8 | 1.49171/57.4 | 5.25 | plane-parallel plate |
| 10 | infinity | 16 | air | 5.2 |  |
| 11 | infinity | 0 | air |  | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.94884E-04 | 4.16216E-06 | -1.44112E-07 | 1.61792E-09 |
| 8 | 0 | 9.93356E-05 | -2.89266E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.82 | mm | 0.0873 | printed | data of Example 2 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | data of Example 2 in text.md |
| f_2 | focal length | position 2 | 21.82 | mm | 0.0873 | printed | data of Example 2 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | 0 | 1/m | 0.1 | printed | data of Example 2 in text.md |
| f_3 | focal length | position 3 | 21.82 | mm | 0.0873 | printed | data of Example 2 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 1 | 1/m | 0.1 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The text names the second variable space D10; the table marks the space after surface 8.
- The object is the display, on surface 1.
- Fresnel surfaces: the slopes are those of the printed curve, but the surface is flat. The height
  of the steps is printed in text.md; the steps themselves are left out here.
- Field: the real ray that passes the center of the pupil at 13.08 degrees, position 1, comes from
  the height 4.99 mm of the display. Its half diagonal is printed as 4.99 mm.
- Diopters at position 2: the table gives -0.14, the patent prints 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
