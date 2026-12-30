# Eyepiece for an electronic viewfinder, 3 elements, 23.8 mm

- lens: US10831016B2/example-4
- source: US10831016B2
- example: Example 4, in text.md
- type: viewfinder eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 23.8
- half_field_deg: 19.05
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder from the patent "Eyepiece optical system and observation
apparatus" by CANON KABUSHIKI KAISHA. It has 3 lens elements. The three lenses are plus, minus and
plus. They move together to set the sight of the user.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop,
  the pupil of the eye.
- Field: object heights up to 8.4.
- No image: the light leaves at -1, 0, -3 and +1 diopters, as if from a point (minus) or toward a
  point (plus) at 1 m in front of the eye; 0.333 m in front of the eye; 1 m behind it. The last
  surface is the pupil of the eye.

| position | object distance | d6 |
|---|---|---|
| 1 | 10.59 | 2.05 |
| 2 | 11.17 | 1.47 |
| 3 | 9.43 | 3.21 |
| 4 | 11.73 | 0.91 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.08 | 5.91 | 1.532/55.8 |  |
| 2 | -13.65 | 3.33 | air | asphere |
| 3 | -7.62 | 3 | 1.636/23.9 | asphere |
| 4 | -29.81 | 2.44 | air |  |
| 5 | 39.56 | 6.5 | 1.532/55.8 |  |
| 6 | -15.35 | d6 | air | asphere |
| 7 | infinity | 0.8 | 1.492/57.4 | plane-parallel plate |
| 8 | infinity | 18 | air |  |
| 9 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 9.51E-05 | 0 |
| 3 | -0.721 | 8.62E-05 | 3.5E-07 |
| 6 | 0 | 8.99E-05 | 9.1E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.8 | mm | 0.0952 | printed | data of Example 4 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | data of Example 4 in text.md |
| f_2 | focal length | position 2 | 23.8 | mm | 0.0952 | printed | data of Example 4 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | 0 | 1/m | 0.1 | printed | data of Example 4 in text.md |
| f_3 | focal length | position 3 | 23.8 | mm | 0.0952 | printed | data of Example 4 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | -3 | 1/m | 0.1 | printed | data of Example 4 in text.md |
| f_4 | focal length | position 4 | 23.8 | mm | 0.0952 | printed | data of Example 4 in text.md |
| dioptre_4 | convergence of the light behind the last surface | at the pupil of the eye, position 4 | 1 | 1/m | 0.1 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The indices are printed with three decimals only, and the focal length with one.
- Surfaces 7 and 8: the patent prints the radius 0.00 for a plane surface.
- Field: the real ray that passes the center of the pupil at 19.05 degrees, position 1, comes from
  the height 8.39 mm of the display. Its half diagonal is printed as 8.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
