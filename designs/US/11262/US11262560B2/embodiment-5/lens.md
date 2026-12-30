# Infrared lens with four plastic lenses, 4 elements, 2.12 mm, f/1.09

- lens: US11262560B2/embodiment-5
- source: US11262560B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 1.09
- half_field_deg: 38.75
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

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.12 | air |  |
| 2 | infinity | -0.12 | air | stop |
| 3 | 1.375 | 0.608 | 1.6229 | plastic, printed 1.643/22.47, asphere |
| 4 | 13.033 | 0.172 | air | asphere |
| 5 | -1.323 | 0.275 | 1.6229 | plastic, printed 1.643/22.47, asphere |
| 6 | -1.325 | 0.207 | air | asphere |
| 7 | -2.008 | 0.32 | 1.6229 | plastic, printed 1.643/22.47, asphere |
| 8 | -1.362 | 0.029 | air | asphere |
| 9 | 1.524 | 0.307 | 1.6229 | plastic, printed 1.643/22.47, asphere |
| 10 | 1.104 | 0.446 | air | asphere |
| 11 | infinity | 0.21 | 1.510 | filter, plane-parallel plate, printed 1.517/64.17 |
| 12 | infinity | 0.45 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.94761 | -5.5368E-02 | 2.3137E-01 | -4.8689E-01 | 5.5812E-01 | -8.867E-01 | 4.4479E-01 |
| 4 | 8.8141 | 2.5249E-02 | -4.7956E-02 | -8.9433E-01 | 1.6367E+00 | -1.1771E+00 | 3.0685E-01 |
| 5 | -0.52281 | 3.492E-01 | -1.1737E-01 | -3.1405E-01 | 1.5572E+00 | -1.6281E+00 | 5.5967E-01 |
| 6 | -0.39399 | 3.5463E-01 | 4.198E-02 | -5.9352E-01 | 2.3114E+00 | -2.5374E+00 | 8.4827E-01 |
| 7 | 1.5911 | 1.9892E-01 | -4.751E-01 | 4.0576E-01 | 3.8307E-01 | 2.8642E-01 | -6.9064E-01 |
| 8 | -1.4492 | -7.3689E-02 | 2.8784E-01 | -1.14E+00 | 2.8498E+00 | -2.8462E+00 | 1.3082E+00 |
| 9 | -16.025 | -1.2826E-01 | -1.1695E-01 | 4.2813E-01 | -8.3786E-01 | 7.7928E-01 | -2.7752E-01 |
| 10 | -6.2754 | -9.7963E-02 | -2.6043E-02 | -3.7361E-02 | 5.7882E-02 | -2.2174E-02 | -2.6406E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | Table 9 in text.md |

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
