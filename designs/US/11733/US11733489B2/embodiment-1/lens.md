# Infrared lens with one glass and four plastic lenses, 5 elements, 3.03 mm, f/2

- lens: US11733489B2/embodiment-1
- source: US11733489B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.03
- f_number: 2.0
- half_field_deg: 44.94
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
- Half field: 44.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.636 | 1.905 | 1.5274 | plastic, printed 1.53/55.6, asphere |
| 2 | 1.933 | 4.067 | air | asphere |
| 3 | infinity | -0.124 | air | stop |
| 4 | 4.562 | 2.07 | 1.5274 | plastic, printed 1.53/55.6, asphere |
| 5 | -2.504 | 0.132 | air | asphere |
| 6 | 23.115 | 0.669 | 1.6220 | plastic, printed 1.64/22.5, asphere |
| 7 | 3 | 0.5 | air | asphere |
| 8 | 11.99 | 1.764 | 1.7183 | glass, printed 1.73/54.7 |
| 9 | -4.153 | 0.069 | air |  |
| 10 | -17.552 | 0.614 | 1.6220 | plastic, printed 1.64/22.5, asphere |
| 11 | 17.696 | 0.7 | air | asphere |
| 12 | infinity | 0.7 | 1.510 | filter, plane-parallel plate, printed 1.52/64.2 |
| 13 | infinity | 2.44 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.7104 | 3.8389E-03 | -4.6257E-04 | 3.4013E-05 | -1.9104E-06 | 6.5708E-08 | -1.1351E-09 | 5.6384E-12 |
| 2 | 0.26145 | -4.0575E-02 | 3.5028E-01 | -1.1237E+00 | 1.384E+00 | -1.0441E+00 | 4.1759E-01 | -5.6927E-02 |
| 4 | 2.4609 | -4.862E-03 | -1.4106E-02 | 1.5167E-02 | -1.1249E-02 | 4.0195E-03 | -5.9561E-04 | -1.3421E-06 |
| 5 | -0.2743 | 3.6062E-02 | -2.4537E-02 | 1.007E-02 | -2.805E-03 | 3.4475E-04 | 1.1437E-05 | -5.7186E-06 |
| 6 | 95.151 | -1.023E-02 | -3.8757E-03 | 3.7599E-03 | -1.918E-03 | 5.8016E-04 | -9.1556E-05 | 5.2247E-06 |
| 7 | -4.4062 | -3.2282E-02 | 1.94E-02 | -5.8483E-03 | 7.9259E-04 | 2.1559E-04 | -8.8885E-05 | 8.0457E-06 |
| 10 | 55.55 | -3.2934E-02 | 5.0953E-03 | -1.316E-04 | 6.4294E-05 | -1.4588E-06 | -3.3103E-06 | 3.2974E-07 |
| 11 | 26.471 | -2.355E-02 | 5.3714E-03 | -3.315E-04 | -4.1645E-05 | 2.4127E-05 | -4.4268E-06 | 2.4438E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | Table 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Index: the patent prints the index and Abbe number at the d line, but its focal lengths hold for
  infrared light. With the d line indices the focal length would be 0.5 to 4 % off. The indices here
  are calculated from the printed focal lengths of the single lenses; within each patent they agree
  to about 0.002 for the same material. With them focal length and image distance fit.
- Wavelength: not printed. 0.85 um is an estimate from the calculated indices. The filter is taken
  as 1.510 there.
- Surface 2: the printed aspheric terms are doubtful. They are about a hundred times larger than
  in the other embodiments, and beyond about 16 degrees no light gets through the lens with them.
  They behave like terms for a scaled height: with every An multiplied by 0.59^(n-1) the rays meet
  within about 13 um at 34 degrees and 6 um on the axis at the full aperture. No scale is printed
  in the patent, so the table keeps the printed terms. The focal length does not depend on them.
- The table was read by an AI from the text of the patent and traced before it was taken.
