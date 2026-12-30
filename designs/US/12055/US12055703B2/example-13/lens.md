# Eyepiece for an electronic viewfinder, 5 elements, 17.45 mm

- lens: US12055703B2/example-13
- source: US12055703B2
- example: Example 13, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.45
- half_field_deg: 19.41
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder from the patent "Observation optical system and image
display apparatus having the same" by CANON KABUSHIKI KAISHA. It has 5 lens elements. One or more of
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
- Stop: surface 14.
- Aperture: 10 mm diameter at the stop.
- Field: object heights up to 6.24.
- No image: the light leaves at -1, 0 and +2 diopters, as if from a point (minus) or toward a point
  (plus) at 1 m in front of the eye; 0.5 m behind it. The last surface is the pupil of the eye.

| position | d3 | d11 |
|---|---|---|
| 1 | 2.022 | 1.905 |
| 2 | 2.334 | 1.595 |
| 3 | 2.93 | 1 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.52100/65.1 | 10 | plane-parallel plate |
| 2 | infinity | 4 | air | 10 |  |
| 3 | infinity | d3 | air | 10 |  |
| 4 | 38.776 | 6.3687 | 1.81600/46.6 | 10.1 |  |
| 5 | -12.5871 | 3.5857 | air | 10.2 | asphere |
| 6 | -6.6567 | 1.9 | 1.80810/22.8 | 9.35 | asphere |
| 7 | -32.3748 | 0.3 | air | 11.1 |  |
| 8 | -57.5405 | 4.834 | 1.81600/46.6 | 11.35 |  |
| 9 | -10.639 | 0.3 | air | 11.65 | asphere |
| 10 | -25.5308 | 2.9964 | 1.51633/64.1 | 11.6 |  |
| 11 | -23.8389 | d11 | air | 11.8 | asphere |
| 12 | 96.2992 | 1.5 | 1.49171/57.4 | 9.8 | Fresnel surface, asphere |
| 13 | 648.2457 | 23 | air | 9.5 | asphere |
| 14 | infinity | 0 | air |  | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1.08884 | 8.42E-05 | -8.15E-07 | 5.98E-09 | -2.31E-11 |
| 6 | -0.903298 | 1.76342E-04 | -6.18E-07 | -1.99E-11 | 1.23E-11 |
| 9 | -1.06676 | 9.97E-05 | -1.37E-07 | -1.31E-09 | 9.42E-12 |
| 11 | 0 | -1.25046E-04 | 7.77E-07 | -2.66E-09 | 0 |
| 12 | 0 | -4.76149E-06 | 3.10404E-07 | -8.18407E-10 | 0 |
| 13 | 0 | 0 | 1.81911E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | data of Example 13 in text.md |
| f_2 | focal length | position 2 | 17.45 | mm | 0.0698 | printed | data of Example 13 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | 0 | 1/m | 0.1 | printed | data of Example 13 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 2 | 1/m | 0.1 | printed | data of Example 13 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object is the display, on surface 1.
- Fresnel surfaces: the slopes are those of the printed curve, but the surface is flat. The height
  of the steps is printed in text.md; the steps themselves are left out here.
- Field: the real ray that passes the center of the pupil at 19.41 degrees, position 1, comes from
  the height 6.24 mm of the display. Its half diagonal is printed as 6.24 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
