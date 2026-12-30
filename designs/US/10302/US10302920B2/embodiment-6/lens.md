# Camera lens for visible and infrared light, 6 elements, 4.633 mm, f/2.4

- lens: US10302920B2/embodiment-6
- source: US10302920B2
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.633
- f_number: 2.4
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for visible and infrared light from the patent "Optical image capturing system" by
ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD.. It has 6 lens elements. A very wide lens for day and night cameras. A plate in
front of the image blocks infrared light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.22024782 | 2.094 | 1.569/56.04 | glass, asphere |
| 2 | 5.493555726 | 11.498 | air | asphere |
| 3 | infinity | 0.2 | air | stop |
| 4 | 233.7424655 | 3.249 | 1.904/31.32 | glass, asphere |
| 5 | -6.930187522 | 0.819 | air | asphere |
| 6 | -25.60651117 | 2 | 2.002/19.32 | glass, asphere |
| 7 | 11.67403806 | 0.019 | air | asphere |
| 8 | 13.10878197 | 4.442 | 1.517/64.20 | glass, asphere |
| 9 | -6.045001257 | 0.208 | air | asphere |
| 10 | 11.107377 | 5.728 | 1.517/64.20 | glass, asphere |
| 11 | -10.53708859 | 0.407 | air | asphere |
| 12 | -7.187644648 | 2.006 | 2.002/19.32 | glass, asphere |
| 13 | 39.985766 | 0.331 | air | asphere |
| 14 | infinity | 1.192 | 1.517/64.13 | plane-parallel plate |
| 15 | infinity | 0.808 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.981357E-04 | -1.340481E-06 | 2.87798E-09 | 0 |
| 2 | 0 | 2.761147E-04 | -6.527141E-06 | 6.215075E-07 | 0 |
| 4 | 0 | -2.060557E-03 | -5.808618E-05 | -1.898289E-05 | 0 |
| 5 | 0 | -2.885247E-03 | 1.238428E-04 | -7.844835E-06 | 0 |
| 6 | 0 | -3.808936E-03 | 1.507847E-04 | -1.544533E-06 | 0 |
| 7 | 0 | -1.473213E-03 | 3.64265E-05 | -1.156921E-06 | 0 |
| 8 | 0 | -7.430699E-04 | 3.759547E-05 | -1.738054E-06 | 0 |
| 9 | 0 | 1.146367E-04 | 3.20673E-05 | 3.291454E-07 | 0 |
| 10 | 0 | 1.844509E-04 | 1.923476E-05 | -7.007774E-07 | 0 |
| 11 | 0 | -1.371738E-03 | 3.985607E-05 | -1.359166E-07 | 0 |
| 12 | 0 | -8.251547E-04 | 5.645082E-05 | -1.685789E-07 | 0 |
| 13 | 0 | -4.585916E-04 | -2.543423E-05 | 9.692976E-07 | -9.32047E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.633 | mm | 0.0185 | printed | lens table of Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 70 deg | 5 | mm | 0.1 | printed | data of Embodiment 6 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The same lens is also meant for infrared light of 850 nm. The image plane for it is not given in
  the lens table.
- The patent prints the index without a wavelength; 1.517/64.13 and 1.497/81.56 are the values at
  the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
- US10746973B2 embodiment 6 is the same lens.
- A4 of surface 13 is printed as -4.385916E-04 here and as -4.585916E-04 in US10746973B2. The printed
  inflection point of this surface (height 1.8312, sagitta 0.0360) and its flat point (height 3.0698)
  need -4.585916E-04, so that is used.
