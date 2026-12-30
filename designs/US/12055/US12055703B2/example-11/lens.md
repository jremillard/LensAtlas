# Eyepiece for an electronic viewfinder, 4 elements, 18.83 mm

- lens: US12055703B2/example-11
- source: US12055703B2
- example: Example 11, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 18.83
- half_field_deg: 18.7
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder from the patent "Observation optical system and image
display apparatus having the same" by CANON KABUSHIKI KAISHA. It has 4 lens elements. One or more of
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
- Field: object heights up to 6.435.
- No image: the light leaves at -1, 0 and +2 diopters, as if from a point (minus) or toward a point
  (plus) at 1 m in front of the eye; 0.5 m behind it. The last surface is the pupil of the eye.

| position | d3 | d11 |
|---|---|---|
| 1 | 1.852 | 1.353 |
| 2 | 2.205 | 1 |
| 3 | 2.92 | 0.285 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.52100/65.1 | 7.75 | plane-parallel plate |
| 2 | infinity | 4 | air | 7.75 |  |
| 3 | infinity | d3 | air | 7.75 |  |
| 4 | -83.7739 | 1.5 | 1.53480/56.0 | 8 | Fresnel surface |
| 5 | -9.1108 | 2.1818 | air | 8 | Fresnel surface, asphere |
| 6 | -7.9417 | 1.9 | 1.65100/21.5 | 8 | Fresnel surface, asphere |
| 7 | -123.7592 | 0.3 | air | 10.5 | Fresnel surface, asphere |
| 8 | 201.5594 | 8.4938 | 1.76802/49.2 | 10.85 |  |
| 9 | -16.5682 | 0.3 | air | 10.85 | asphere |
| 10 | -125.9546 | 4.705 | 1.53480/56.0 | 10.5 |  |
| 11 | -19.5914 | d11 | air | 10.5 | asphere |
| 12 | infinity | 0.8 | 1.49171/57.4 | 10 | plane-parallel plate |
| 13 | infinity | 23 | air | 10 |  |
| 14 | infinity | 0 | air |  | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -7.79739 | -4.73562E-04 | 4.06421E-06 | 2.58803E-08 | 0 |
| 6 | -4.79729 | -6.05517E-04 | 2.42123E-06 | 5.0927E-08 | -4.41561E-10 |
| 7 | 0 | 1.19583E-04 | -8.70038E-07 | 3.11891E-10 | 0 |
| 9 | -2.08074 | -1.14944E-04 | 3.43704E-07 | -1.93777E-09 | 4.4226E-12 |
| 11 | -9.75863 | -7.63496E-05 | 1.44143E-07 | 6.49972E-10 | -3.70039E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.83 | mm | 0.0753 | printed | data of Example 11 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | data of Example 11 in text.md |
| f_2 | focal length | position 2 | 18.83 | mm | 0.0753 | printed | data of Example 11 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | 0 | 1/m | 0.1 | printed | data of Example 11 in text.md |
| f_3 | focal length | position 3 | 18.83 | mm | 0.0753 | printed | data of Example 11 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 2 | 1/m | 0.1 | printed | data of Example 11 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object is the display, on surface 1.
- Fresnel surfaces: the slopes are those of the printed curve, but the surface is flat. The height
  of the steps is printed in text.md; the steps themselves are left out here.
- Field: the real ray that passes the center of the pupil at 18.7 degrees, position 1, comes from
  the height 6.43 mm of the display. Its half diagonal is printed as 6.435 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
