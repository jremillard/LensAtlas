# Infrared lens with four plastic lenses, 4 elements, 3.43 mm, f/1.5

- lens: US11614605B2/embodiment-7
- source: US11614605B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.43
- f_number: 1.5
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
| 1 | 1.84 | 0.926 | 1.6205 | plastic, printed 1.64/22.46, asphere |
| 2 | 3.799 | 0.16 | air | asphere |
| 3 | infinity | 0.483 | air | stop |
| 4 | -7.915 | 0.653 | 1.6205 | plastic, printed 1.64/22.46, asphere |
| 5 | -21.203 | 0.198 | air | asphere |
| 6 | -6.487 | 0.67 | 1.6205 | plastic, printed 1.64/22.46, asphere |
| 7 | -1.281 | 0.232 | air | asphere |
| 8 | 6.827 | 0.662 | 1.6205 | plastic, printed 1.64/22.46, asphere |
| 9 | 1.412 | 0.568 | air | asphere |
| 10 | infinity | 0.3 | 1.510 | filter, plane-parallel plate, printed 1.52/64.17 |
| 11 | infinity | 0.2 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.28529 | 1.7404E-02 | -2.3753E-03 | 4.1821E-03 | 3.9124E-03 | 4.7498E-04 | -2.6507E-03 | 1.0737E-03 |
| 2 | 0.25985 | 1.9343E-02 | 2.3848E-02 | -1.8802E-02 | -9.6682E-03 | 3.1199E-02 | -1.0243E-02 | -4.51E-03 |
| 4 | 56.636 | -9.6725E-02 | -2.5137E-02 | -1.6071E-02 | 1.6859E-02 | -1.204E-02 | 7.0591E-03 | -2.5916E-02 |
| 5 | -52.578 | -4.0747E-02 | -1.7986E-02 | -4.1106E-02 | 1.6502E-02 | 6.8849E-03 | -7.0619E-03 | 1.1693E-03 |
| 6 | -127.74 | 1.321E-02 | 2.9626E-02 | -7.4482E-02 | 5.139E-02 | -1.9515E-02 | 4.176E-03 | -4.2138E-04 |
| 7 | -1.0673 | 9.3357E-02 | -5.117E-02 | 2.7274E-02 | -7.5335E-03 | 1.6643E-03 | -5.3221E-04 | 8.4247E-05 |
| 8 | -25.778 | -6.756E-02 | -5.2774E-03 | 6.6632E-03 | 5.4469E-04 | -7.4001E-04 | 1.4224E-04 | -9.2006E-06 |
| 9 | -7.2869 | -2.2233E-02 | -1.391E-02 | 9.3622E-03 | -2.7588E-03 | 4.1883E-04 | -2.9967E-05 | 7.1554E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | Table 13 in text.md |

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
