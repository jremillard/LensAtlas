# Infrared lens with four plastic lenses, 4 elements, 3.38 mm, f/1.4

- lens: US11614605B2/embodiment-5
- source: US11614605B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 1.4
- half_field_deg: 39.445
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

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.445 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.26 | air | stop |
| 2 | 2.232 | 0.589 | 1.6203 | plastic, printed 1.64/22.46, asphere |
| 3 | 2.792 | 0.318 | air | asphere |
| 4 | 2.919 | 0.686 | 1.6203 | plastic, printed 1.64/22.46, asphere |
| 5 | 5.779 | 0.612 | air | asphere |
| 6 | -3.858 | 0.603 | 1.6203 | plastic, printed 1.64/22.46, asphere |
| 7 | -1.721 | 0.031 | air | asphere |
| 8 | 1.944 | 0.504 | 1.6203 | plastic, printed 1.64/22.46, asphere |
| 9 | 1.41 | 1.284 | air | asphere |
| 10 | infinity | 0.3 | 1.510 | filter, plane-parallel plate, printed 1.52/64.17 |
| 11 | infinity | 0.1 | air |  |

Materials are indices at the working wavelength.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3586 | -9.835E-03 | 4.5309E-03 | 3.6157E-04 | -9.3815E-04 | -8.3781E-05 | -2.282E-05 | -8.293E-06 |
| 3 | -0.73041 | -2.6841E-02 | -3.7106E-03 | 4.2665E-03 | -1.2864E-03 | -3.0563E-04 | -8.5068E-05 | 4.7049E-05 |
| 4 | -0.63677 | -1.5491E-02 | -4.4793E-03 | 9.9119E-04 | -7.4943E-04 | 5.2669E-04 | 8.6538E-07 | -1.4715E-05 |
| 5 | 5.6361 | 2.8914E-03 | -1.6346E-03 | -7.5062E-03 | 2.197E-03 | -5.409E-04 | 1.0836E-04 | 2.016E-05 |
| 6 | -34.898 | -7.3079E-03 | 2.491E-02 | -3.5133E-02 | 1.9742E-02 | -6.3668E-03 | 1.0425E-03 | -6.2771E-05 |
| 7 | -1.1135 | 6.7436E-02 | -3.8211E-02 | 1.2949E-02 | -2.5665E-03 | 6.7282E-04 | -8.2071E-05 | 1.8074E-05 |
| 8 | -4.1483 | -3.6355E-02 | -5.8405E-03 | 2.7098E-03 | 1.7208E-04 | -2.3098E-04 | 3.7133E-05 | -1.5256E-06 |
| 9 | -4.4648 | -1.7713E-02 | -8.3758E-03 | 4.4804E-03 | -1.0759E-03 | 1.3073E-04 | -7.8198E-06 | 1.1919E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | Table 9 in text.md |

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
