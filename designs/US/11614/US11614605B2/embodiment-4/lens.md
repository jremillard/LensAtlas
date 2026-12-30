# Infrared lens with four plastic lenses, 4 elements, 3.6 mm, f/1.44

- lens: US11614605B2/embodiment-4
- source: US11614605B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.6
- f_number: 1.44
- half_field_deg: 37.275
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
- Half field: 37.275 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.872 | 0.575 | 1.6202 | plastic, printed 1.64/22.46, asphere |
| 2 | 2.308 | 0.404 | air | asphere |
| 3 | infinity | -0.012 | air | stop |
| 4 | 2.244 | 0.448 | 1.6202 | plastic, printed 1.64/22.46, asphere |
| 5 | 3.784 | 0.982 | air | asphere |
| 6 | -3.22 | 0.427 | 1.6202 | plastic, printed 1.64/22.46, asphere |
| 7 | -1.62 | 0.026 | air | asphere |
| 8 | 1.905 | 0.505 | 1.6202 | plastic, printed 1.64/22.46, asphere |
| 9 | 1.212 | 1.082 | air | asphere |
| 10 | infinity | 0.203 | 1.510 | filter, plane-parallel plate, printed 1.52/64.17 |
| 11 | infinity | 0.15 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.92397 | -6.0447E-03 | 6.0354E-03 | 1.2781E-03 | -1.8471E-03 | 1.9184E-04 | 6.7456E-05 | -2.7689E-07 |
| 2 | -0.25617 | -3.3614E-02 | -1.0597E-02 | 1.0058E-02 | -2.9441E-03 | -6.348E-04 | -9.8524E-05 | 2.3715E-04 |
| 4 | -1.2263 | -3.8963E-02 | 4.7851E-02 | -1.2312E-01 | 1.3206E-01 | -8.9063E-02 | 3.2521E-02 | -4.4845E-03 |
| 5 | 2.8172 | -9.0749E-03 | -2.4294E-02 | 9.7045E-03 | -2.0514E-02 | 8.5069E-03 | 2.4898E-04 | -2.9577E-04 |
| 6 | -69.096 | -2.7624E-02 | -7.6814E-03 | 5.4973E-02 | -1.0948E-01 | 8.5829E-02 | -3.2602E-02 | 4.6063E-03 |
| 7 | -1.0893 | 8.9962E-02 | -9.6546E-02 | 9.619E-02 | -7.4862E-02 | 3.4766E-02 | -8.6574E-03 | 9.5165E-04 |
| 8 | -12.554 | -5.6152E-02 | -5.6476E-03 | 6.3783E-03 | 4.9051E-04 | -7.4715E-04 | 1.4279E-04 | -8.6941E-06 |
| 9 | -6.3604 | -2.554E-02 | -1.3585E-02 | 9.4179E-03 | -2.7597E-03 | 4.1691E-04 | -3.0282E-05 | 7.2385E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0144 | printed | Table 7 in text.md |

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
