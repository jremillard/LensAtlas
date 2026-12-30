# Infrared lens with four plastic lenses, 4 elements, 2.13 mm, f/1.14

- lens: US11262560B2/embodiment-4
- source: US11262560B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- f_number: 1.14
- half_field_deg: 38.1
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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | infinity | -0.05 | air | stop |
| 3 | 1.326 | 0.628 | 1.6153 | plastic, printed 1.636/23.97, asphere |
| 4 | -19.307 | 0.095 | air | asphere |
| 5 | -1.416 | 0.324 | 1.6153 | plastic, printed 1.636/23.97, asphere |
| 6 | -1.513 | 0.192 | air | asphere |
| 7 | -1.062 | 0.271 | 1.6153 | plastic, printed 1.636/23.97, asphere |
| 8 | -0.965 | 0.033 | air | asphere |
| 9 | 1.692 | 0.319 | 1.6153 | plastic, printed 1.636/23.97, asphere |
| 10 | 1.22 | 0.468 | air | asphere |
| 11 | infinity | 0.21 | 1.510 | filter, plane-parallel plate, printed 1.517/64.17 |
| 12 | infinity | 0.45 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.74145 | -7.2115E-02 | 2.227E-01 | -5.016E-01 | 4.6216E-01 | -9.9356E-01 | 5.6477E-01 |
| 4 | -110.74 | -2.9276E-02 | -9.7072E-03 | -8.7895E-01 | 1.6117E+00 | -1.226E+00 | 3.4157E-01 |
| 5 | -0.71821 | 3.7014E-01 | -7.3933E-02 | -4.4861E-01 | 1.5997E+00 | -1.6123E+00 | 5.6958E-01 |
| 6 | -0.56275 | 3.9031E-01 | -2.7197E-02 | -4.0306E-01 | 1.5759E+00 | -1.7099E+00 | 4.3946E-01 |
| 7 | -0.3125 | 2.2553E-01 | -1.3135E-01 | -1.28E-01 | 1.9634E+00 | -1.5821E+00 | -1.3424E-01 |
| 8 | -1.4231 | -6.272E-03 | 2.7855E-01 | -7.6786E-02 | 5.1479E-01 | -7.2367E-01 | 1.0561E+00 |
| 9 | -25.179 | -4.1288E-02 | -1.2482E-01 | 3.5445E-01 | -8.0165E-01 | 6.176E-01 | -1.2742E-01 |
| 10 | -10.258 | -5.3132E-02 | -5.918E-02 | -3.2862E-02 | 5.1548E-02 | -3.1539E-02 | 4.9598E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.00852 | printed | Table 7 in text.md |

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
