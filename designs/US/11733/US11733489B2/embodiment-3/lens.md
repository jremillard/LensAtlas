# Infrared lens with one glass and four plastic lenses, 5 elements, 4.3 mm, f/2.1

- lens: US11733489B2/embodiment-3
- source: US11733489B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.3
- f_number: 2.1
- half_field_deg: 38.355
- wavelength_um: 0.85
- reading: AI

## Description

An infrared lens with one glass and four plastic lenses from the patent "Five-piece infrared single
wavelength lens system" by NEWMAX TECHNOLOGY CO., LTD.. It has 5 lens elements. It works with one
color of invisible light and is fast, as needed for cameras that measure distance or recognize
faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength in the infrared, see the notes. The printed index
  and Abbe number at the d line (587.6 nm) are in the remarks.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.355 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.207 | 0.455 | 1.5281 | plastic, printed 1.53/55.6, asphere |
| 2 | 1.374 | 1.554 | air | asphere |
| 3 | infinity | 0.036 | air | stop |
| 4 | 7.467 | 1.683 | 1.5281 | plastic, printed 1.53/55.6, asphere |
| 5 | -2.072 | 0.029 | air | asphere |
| 6 | 8.748 | 1.081 | 1.6234 | plastic, printed 1.64/22.5, asphere |
| 7 | 2.01 | 0.273 | air | asphere |
| 8 | 8.786 | 1.615 | 1.7193 | glass, printed 1.73/54.7 |
| 9 | -4.518 | 0.11 | air |  |
| 10 | -114.808 | 0.781 | 1.6234 | plastic, printed 1.64/22.5, asphere |
| 11 | 43.978 | 1.251 | air | asphere |
| 12 | infinity | 0.7 | 1.510 | filter, plane-parallel plate, printed 1.52/64.2 |
| 13 | infinity | 2.35 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.47733 | -1.4453E-03 | -2.5932E-03 | -1.4082E-04 | 6.4989E-05 | 7.928E-06 | -4.3786E-06 | 3.3485E-07 |
| 2 | -0.44302 | 1.4125E-02 | 8.6994E-03 | -9.438E-03 | 2.929E-03 | 1.7388E-03 | -1.3928E-03 | 2.9323E-04 |
| 4 | 10.497 | 9.4637E-03 | -1.4951E-02 | 1.5707E-02 | -1.0482E-02 | 3.7524E-03 | -6.8295E-04 | 4.8273E-05 |
| 5 | -0.57719 | 4.2927E-02 | -2.4226E-02 | 9.4502E-03 | -2.6687E-03 | 3.4672E-04 | 1.1906E-05 | -5.5666E-06 |
| 6 | 15.179 | -1.8467E-02 | -2.1777E-03 | 2.6153E-03 | -1.7587E-03 | 5.3034E-04 | -8.1041E-05 | 5.4968E-06 |
| 7 | -4.44 | -3.5807E-02 | 1.6064E-02 | -5.5898E-03 | 6.2929E-04 | 1.975E-04 | -7.0713E-05 | 6.6981E-06 |
| 10 | -502.71 | -2.6327E-02 | -1.0701E-03 | -5.0863E-04 | 1.1279E-04 | 1.5002E-05 | 2.4131E-06 | -6.3361E-07 |
| 11 | 241.51 | -8.9119E-03 | -1.3679E-03 | 5.9375E-04 | -4.791E-05 | 1.6501E-05 | -3.7389E-06 | 3.0013E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.0172 | printed | Table 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Index: the patent prints the index and Abbe number at the d line, but its focal lengths hold for
  infrared light. With the d line indices the focal length would be 0.5 to 4 % off. The indices here
  are calculated from the printed focal lengths of the single lenses; within each patent they agree
  to about 0.002 for the same material. With them focal length and image distance fit.
- Wavelength: not printed. 0.85 um is an estimate from the calculated indices. The filter is taken
  as 1.510 there.
- The table was read by an AI from the text of the patent and traced before it was taken.
