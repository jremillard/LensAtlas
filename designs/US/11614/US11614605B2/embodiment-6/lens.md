# Infrared lens with four plastic lenses, 4 elements, 3.4 mm, f/1.45

- lens: US11614605B2/embodiment-6
- source: US11614605B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.4
- f_number: 1.45
- half_field_deg: 38.99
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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.99 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.245 | air | stop |
| 2 | 2.208 | 0.426 | 1.6200 | plastic, printed 1.64/22.46, asphere |
| 3 | 3.11 | 0.406 | air | asphere |
| 4 | 3.187 | 0.519 | 1.6200 | plastic, printed 1.64/22.46, asphere |
| 5 | 8.699 | 1.018 | air | asphere |
| 6 | -3.647 | 0.533 | 1.6200 | plastic, printed 1.64/22.46, asphere |
| 7 | -1.362 | 0.066 | air | asphere |
| 8 | 2.911 | 0.649 | 1.6200 | plastic, printed 1.64/22.46, asphere |
| 9 | 1.156 | 0.829 | air | asphere |
| 10 | infinity | 0.3 | 1.510 | filter, plane-parallel plate, printed 1.52/64.17 |
| 11 | infinity | 0.15 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3151 | -1.1353E-02 | -1.1097E-03 | -2.6549E-03 | -3.4945E-03 | 4.0545E-04 | 4.0444E-04 | -2.6816E-04 |
| 3 | -0.5798 | -3.6068E-02 | -1.8592E-02 | 4.1519E-03 | -5.0545E-03 | -4.3381E-04 | 5.8674E-04 | 1.2492E-04 |
| 4 | -1.0557 | -3.9301E-02 | 4.1705E-02 | -1.2779E-01 | 1.3117E-01 | -8.8422E-02 | 3.3044E-02 | -5.4752E-03 |
| 5 | 3.6767 | -4.4592E-03 | -2.7933E-02 | 7.7623E-03 | -1.9283E-02 | 8.8257E-03 | -1.0783E-04 | -5.4014E-04 |
| 6 | -22.047 | -2.1105E-02 | -2.0722E-03 | 5.3671E-02 | -1.1175E-01 | 8.6921E-02 | -3.203E-02 | 4.5547E-03 |
| 7 | -1.4112 | 9.7568E-02 | -9.99E-02 | 9.6277E-02 | -7.4387E-02 | 3.511E-02 | -8.6355E-03 | 8.8343E-04 |
| 8 | -12.975 | -4.9282E-02 | -5.6475E-03 | 5.6999E-03 | 4.6539E-04 | -7.2354E-04 | 1.442E-04 | -9.0347E-06 |
| 9 | -5.2993 | -2.393E-02 | -9.6844E-03 | 7.9582E-03 | -2.514E-03 | 4.1467E-04 | -3.6082E-05 | 1.3135E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4 | mm | 0.0136 | printed | Table 11 in text.md |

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
