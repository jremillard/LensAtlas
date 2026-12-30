# Eyepiece for an electronic viewfinder, 4 elements, 14.7 mm

- lens: US10831016B2/example-2
- source: US10831016B2
- example: Example 2, in text.md
- type: viewfinder eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 14.7
- half_field_deg: 18.3
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder from the patent "Eyepiece optical system and observation
apparatus" by CANON KABUSHIKI KAISHA. It has 4 lens elements. The three lenses are plus, minus and
plus. They move together to set the sight of the user.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop,
  the pupil of the eye.
- Field: object heights up to 4.95.
- No image: the light leaves at -1, 0, -3 and +1 diopters, as if from a point (minus) or toward a
  point (plus) at 1 m in front of the eye; 0.333 m in front of the eye; 1 m behind it. The last
  surface is the pupil of the eye.

| position | object distance | d8 |
|---|---|---|
| 1 | 4.79 | 1.45 |
| 2 | 5.01 | 1.23 |
| 3 | 4.33 | 1.9 |
| 4 | 5.22 | 1.01 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.07 | 4.36 | 1.535/56.0 |  |
| 2 | -9.92 | 2.7 | air | asphere |
| 3 | -5.72 | 3.11 | 1.636/23.9 | asphere |
| 4 | -15.04 | 0.22 | air |  |
| 5 | 26.99 | 3.49 | 1.535/56.0 |  |
| 6 | -34.56 | 0.23 | air |  |
| 7 | 230.09 | 3.67 | 1.535/56.0 |  |
| 8 | -16.03 | d8 | air | asphere |
| 9 | infinity | 0.7 | 1.492/57.4 | plane-parallel plate |
| 10 | infinity | 18 | air |  |
| 11 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | 0 | 1.91E-04 |
| 3 | -1 | -2.29E-04 |
| 8 | 0 | 1.71E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.7 | mm | 0.0588 | printed | data of Example 2 in text.md |
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | data of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.7 | mm | 0.0588 | printed | data of Example 2 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | 0 | 1/m | 0.1 | printed | data of Example 2 in text.md |
| f_3 | focal length | position 3 | 14.7 | mm | 0.0588 | printed | data of Example 2 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | -3 | 1/m | 0.1 | printed | data of Example 2 in text.md |
| f_4 | focal length | position 4 | 14.7 | mm | 0.0588 | printed | data of Example 2 in text.md |
| dioptre_4 | convergence of the light behind the last surface | at the pupil of the eye, position 4 | 1 | 1/m | 0.1 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The indices are printed with three decimals only, and the focal length with one.
- The patent prints the radius 0.00 for a plane surface.
- Field: the real ray that passes the center of the pupil at 18.3 degrees, position 1, comes from
  the height 4.98 mm of the display. Its half diagonal is printed as 4.95 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
