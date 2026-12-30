# Eyepiece for an electronic viewfinder, 2 elements, 21.78 mm

- lens: US12055703B2/example-4
- source: US12055703B2
- example: Example 4, in text.md
- type: viewfinder eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 21.78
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
- Stop: surface 10.
- Aperture: 7.5 mm diameter at the stop.
- Field: object heights up to 4.99.
- No image: the light leaves at -1, 0 and +1 diopters, as if from a point (minus) or toward a point
  (plus) at 1 m in front of the eye; 1 m behind it. The last surface is the pupil of the eye.

| position | d3 | d7 |
|---|---|---|
| 1 | 15.66 | 3.055 |
| 2 | 16.093 | 2.623 |
| 3 | 16.618 | 2.097 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.52310/65.0 | 10 | plane-parallel plate |
| 2 | infinity | 1.35 | air | 10 |  |
| 3 | infinity | d3 | air | 10 |  |
| 4 | -11.8756 | 1.7 | 1.63550/23.9 | 5 | Fresnel surface |
| 5 | -47.5094 | 0.1 | air | 5.35 |  |
| 6 | 16.7894 | 1.5014 | 1.53160/55.8 | 5.5 | Fresnel surface, asphere |
| 7 | -10.9428 | d7 | air | 5.5 | Fresnel surface, asphere |
| 8 | infinity | 0.8 | 1.49171/57.4 | 5.25 | plane-parallel plate |
| 9 | infinity | 16 | air | 5.2 |  |
| 10 | infinity | 0 | air |  | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.08279E-04 | 1.04626E-05 | -1.94268E-07 | 2.03695E-09 |
| 7 | 0 | -4.77431E-05 | 3.86916E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.78 | mm | 0.0871 | printed | data of Example 4 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | data of Example 4 in text.md |
| f_2 | focal length | position 2 | 21.78 | mm | 0.0871 | printed | data of Example 4 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | 0 | 1/m | 0.1 | printed | data of Example 4 in text.md |
| f_3 | focal length | position 3 | 21.78 | mm | 0.0871 | printed | data of Example 4 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 1 | 1/m | 0.1 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The text names the second variable space D10; the table marks the space after surface 7.
- The object is the display, on surface 1.
- Fresnel surfaces: the slopes are those of the printed curve, but the surface is flat. The height
  of the steps is printed in text.md; the steps themselves are left out here.
- Field: the real ray that passes the center of the pupil at 13.08 degrees, position 1, comes from
  the height 4.99 mm of the display. Its half diagonal is printed as 4.99 mm.
- Diopters at position 2: the table gives -0.16, the patent prints 0.
- The table was read by an AI from the text of the patent and traced before it was taken.
