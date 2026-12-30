# Infrared lens with four plastic lenses, 4 elements, 3.37 mm, f/1.4

- lens: US11614605B2/embodiment-3
- source: US11614605B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.37
- f_number: 1.4
- half_field_deg: 38.87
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
- Half field: 38.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.925 | 0.489 | 1.6203 | plastic, printed 1.64/22.46, asphere |
| 2 | 2.372 | 0.25 | air | asphere |
| 3 | infinity | 0.129 | air | stop |
| 4 | 2.576 | 0.528 | 1.6203 | plastic, printed 1.64/22.46, asphere |
| 5 | 5.064 | 0.977 | air | asphere |
| 6 | -3.913 | 0.445 | 1.6203 | plastic, printed 1.64/22.46, asphere |
| 7 | -1.519 | 0.028 | air | asphere |
| 8 | 2.107 | 0.57 | 1.6203 | plastic, printed 1.64/22.46, asphere |
| 9 | 1.162 | 0.871 | air | asphere |
| 10 | infinity | 0.3 | 1.510 | filter, plane-parallel plate, printed 1.52/64.17 |
| 11 | infinity | 0.2 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.98054 | -6.9562E-03 | 4.8781E-03 | -1.3952E-04 | -2.0793E-03 | 2.9454E-04 | 1.6538E-04 | -7.7046E-05 |
| 2 | -0.36778 | -3.4899E-02 | -1.3071E-02 | 8.8444E-03 | -3.7924E-03 | -1.2608E-03 | -1.3444E-04 | 4.9264E-04 |
| 4 | -1.5003 | -2.6771E-02 | -1.4077E-02 | -7.4414E-03 | -5.1498E-03 | 1.171E-03 | 3.8316E-04 | 3.8923E-04 |
| 5 | 2.5833 | -8.3561E-03 | -1.6059E-02 | -1.9426E-02 | 6.9671E-03 | -1.0113E-03 | 3.5772E-04 | 6.2708E-05 |
| 6 | -51.515 | -1.5742E-02 | 4.2257E-02 | -7.0795E-02 | 5.1438E-02 | -2.0683E-02 | 3.6623E-03 | -3.3184E-04 |
| 7 | -1.1978 | 9.283E-02 | -5.8381E-02 | 2.7359E-02 | -7.2445E-03 | 1.6739E-03 | -5.2477E-04 | 8.8103E-05 |
| 8 | -10.873 | -5.1158E-02 | -5.7826E-03 | 6.3893E-03 | 5.0883E-04 | -7.4377E-04 | 1.4279E-04 | -8.9652E-06 |
| 9 | -5.528 | -2.236E-02 | -1.337E-02 | 9.4054E-03 | -2.7553E-03 | 4.1825E-04 | -3.0218E-05 | 7.0435E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | Table 5 in text.md |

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
