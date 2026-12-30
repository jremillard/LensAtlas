# Infrared lens with one glass and four plastic lenses, 5 elements, 4.29 mm, f/2.1

- lens: US11733489B2/embodiment-4
- source: US11733489B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.29
- f_number: 2.1
- half_field_deg: 38.535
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
- Half field: 38.535 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.834 | 0.785 | 1.5366 | plastic, printed 1.54/56, asphere |
| 2 | 1.813 | 1.359 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 11.138 | 2.122 | 1.5366 | plastic, printed 1.54/56, asphere |
| 5 | -1.914 | 0.033 | air | asphere |
| 6 | 7.288 | 1.285 | 1.6236 | plastic, printed 1.64/22.5, asphere |
| 7 | 1.862 | 0.436 | air | asphere |
| 8 | 4.796 | 1.944 | 1.6832 | glass, printed 1.69/53.2, asphere |
| 9 | -5.307 | 0.04 | air | asphere |
| 10 | -16.725 | 0.558 | 1.6236 | plastic, printed 1.64/22.5, asphere |
| 11 | 29.332 | 1.085 | air | asphere |
| 12 | infinity | 0.3 | 1.510 | filter, plane-parallel plate, printed 1.52/64.2 |
| 13 | infinity | 2.35 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.8004 | 1.7605E-02 | -4.6804E-03 | 3.9942E-04 | 3.6836E-05 | -3.0842E-05 | 6.1779E-06 | -4.3813E-07 |
| 2 | -0.075235 | 4.4391E-02 | 5.3929E-03 | -3.8366E-03 | 7.615E-04 | 1.4384E-03 | -9.2273E-04 | 1.9933E-04 |
| 4 | 20.173 | 8.9612E-03 | -1.0051E-02 | 1.1991E-02 | -8.6366E-03 | 3.2395E-03 | -5.506E-04 | 2.9672E-05 |
| 5 | -0.70524 | 3.715E-02 | -1.9357E-02 | 7.4354E-03 | -2.0596E-03 | 3.0196E-04 | -1.0752E-05 | -6.109E-07 |
| 6 | 4.3796 | -7.564E-03 | -1.3425E-03 | 2.0917E-03 | -1.3933E-03 | 4.1796E-04 | -5.936E-05 | 3.3298E-06 |
| 7 | -4.2584 | -1.5752E-02 | 1.3571E-02 | -4.1846E-03 | 4.1577E-04 | 1.3853E-04 | -5.0107E-05 | 4.9E-06 |
| 8 | -5.8959 | 1.7611E-04 | 2.2411E-03 | -1.003E-04 | -4.3496E-05 | 0 | 0 | 0 |
| 9 | -0.13007 | 3.9361E-04 | -1.4468E-03 | 3.2237E-04 | 3.5032E-05 | -1.0904E-05 | 0 | 0 |
| 10 | -185.83 | -1.8686E-02 | -8.5804E-05 | 1.1579E-05 | 1.2675E-04 | -7.3809E-06 | -1.6901E-06 | 9.3205E-08 |
| 11 | 157.26 | -1.57E-03 | -9.3068E-04 | 6.015E-04 | -8.5972E-05 | 2.9712E-06 | 1.3616E-06 | -2.0003E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.0172 | printed | Table 7 in text.md |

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
