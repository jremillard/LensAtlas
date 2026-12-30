# Infrared lens with four plastic lenses, 4 elements, 3.4 mm, f/1.45

- lens: US11614605B2/embodiment-1
- source: US11614605B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.4
- f_number: 1.45
- half_field_deg: 39
- wavelength_um: 0.85
- reading: AI

## Description

An infrared lens with four plastic lenses from the patent "Four-piece infrared single wavelength
lens system" by NEWMAX TECHNOLOGY CO., LTD.. It has 4 lens elements. It works with one color of
invisible light and is fast, as needed for cameras that measure distance or recognize faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the working wavelength in the infrared, see the notes. The printed index
  and Abbe number at the d line (587.6 nm) are in the remarks.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 700 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.259 | 0.434 | 1.6204 | plastic, printed 1.64/22.46, asphere |
| 2 | 3.239 | 0.162 | air | asphere |
| 3 | infinity | 0.244 | air | stop |
| 4 | 3.288 | 0.557 | 1.6204 | plastic, printed 1.64/22.46, asphere |
| 5 | 9.145 | 1.021 | air | asphere |
| 6 | -3.521 | 0.513 | 1.6204 | plastic, printed 1.64/22.46, asphere |
| 7 | -1.305 | 0.052 | air | asphere |
| 8 | 3.005 | 0.661 | 1.6204 | plastic, printed 1.64/22.46, asphere |
| 9 | 1.128 | 0.828 | air | asphere |
| 10 | infinity | 0.3 | 1.510 | filter, plane-parallel plate, printed 1.52/64.17 |
| 11 | infinity | 0.15 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.308 | -1.1613E-02 | -1.4561E-03 | -2.6458E-03 | -3.3318E-03 | 4.4154E-04 | 3.8766E-04 | -3.153E-04 |
| 2 | -0.46955 | -3.5468E-02 | -1.9485E-02 | 3.8165E-03 | -5.0363E-03 | -2.9406E-04 | 5.9903E-04 | 8.3576E-05 |
| 4 | -1.1646 | -3.9067E-02 | 4.122E-02 | -1.283E-01 | 1.3096E-01 | -8.8544E-02 | 3.3049E-02 | -5.4036E-03 |
| 5 | 8.2438 | -3.681E-03 | -2.9143E-02 | 7.6634E-03 | -1.9227E-02 | 8.8583E-03 | -3.8361E-05 | -5.4451E-04 |
| 6 | -18.899 | -1.9868E-02 | -1.7418E-04 | 5.4018E-02 | -1.1186E-01 | 8.6873E-02 | -3.2033E-02 | 4.5782E-03 |
| 7 | -1.4412 | 9.8755E-02 | -9.9269E-02 | 9.644E-02 | -7.4318E-02 | 3.5141E-02 | -8.6402E-03 | 8.8224E-04 |
| 8 | -15.073 | -4.8207E-02 | -5.3617E-03 | 5.7067E-03 | 4.5852E-04 | -7.2547E-04 | 1.4404E-04 | -8.9727E-06 |
| 9 | -5.4988 | -2.3317E-02 | -9.7566E-03 | 7.9585E-03 | -2.5121E-03 | 4.1486E-04 | -3.6105E-05 | 1.3025E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | Table 1 in text.md |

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
