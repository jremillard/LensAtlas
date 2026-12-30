# Infrared lens with four plastic lenses, 4 elements, 1.91 mm, f/1.12

- lens: US11262560B2/embodiment-2
- source: US11262560B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.91
- f_number: 1.12
- half_field_deg: 41.55
- wavelength_um: 0.85
- reading: AI

## Description

An infrared lens with four plastic lenses from the patent "Four-piece infrared single wavelength
lens system having specified relative focal lengths" by NEWMAX TECHNOLOGY CO., LTD.. It has 4 lens
elements. It works with one color of invisible light and is fast, as needed for cameras that measure
distance or recognize faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength in the infrared, see the notes. The printed index
  and Abbe number at the d line (587.6 nm) are in the remarks.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.179 | air |  |
| 2 | infinity | -0.179 | air | stop |
| 3 | 1.167 | 0.285 | 1.6174 | plastic, printed 1.642/22.41, asphere |
| 4 | 1.042 | 0.158 | air | asphere |
| 5 | 1.416 | 0.541 | 1.6174 | plastic, printed 1.642/22.41, asphere |
| 6 | 4.742 | 0.273 | air | asphere |
| 7 | -3.952 | 0.39 | 1.6174 | plastic, printed 1.642/22.41, asphere |
| 8 | -1.118 | 0.034 | air | asphere |
| 9 | 1.199 | 0.298 | 1.6174 | plastic, printed 1.642/22.41, asphere |
| 10 | 0.855 | 0.424 | air | asphere |
| 11 | infinity | 0.3 | 1.510 | filter, plane-parallel plate, printed 1.517/64.17 |
| 12 | infinity | 0.3 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.3375 | -5.7726E-02 | -1.1778E-01 | 3.8161E-01 | -6.1462E-01 | 3.0483E-01 | -1.2136E-01 | 7.8681E-02 |
| 4 | -0.87976 | -2.2561E-01 | -4.113E-02 | 3.3449E-01 | -6.4893E-01 | 3.6999E-01 | -1.2328E-01 | 1.7845E-01 |
| 5 | -0.14908 | -1.3155E-01 | -8.8587E-03 | 1.9932E-01 | -8.9135E-01 | 1.2219E+00 | -6.5868E-01 | 1.4616E-01 |
| 6 | 2.6578 | -4.9772E-02 | 3.0901E-01 | -1.3069E+00 | 1.8932E+00 | -1.7672E+00 | 9.456E-01 | -1.7226E-01 |
| 7 | -223.72 | -3.3211E-02 | 1.2416E+00 | -6.1987E+00 | 1.5129E+01 | -2.061E+01 | 1.4817E+01 | -4.3777E+00 |
| 8 | -0.34023 | 6.2264E-01 | -1.5636E+00 | 2.7883E+00 | -2.603E+00 | 1.3647E+00 | -3.7415E-01 | 1.2925E-01 |
| 9 | -1.8153 | -3.7003E-01 | -1.2926E-01 | 1.6627E-01 | 2.3069E-01 | -5.6464E-01 | 3.8511E-01 | -8.1487E-02 |
| 10 | -4.1091 | -8.8486E-02 | -3.6141E-01 | 7.4053E-01 | -7.8884E-01 | 4.546E-01 | -1.3056E-01 | 1.3152E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | Table 3 in text.md |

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
