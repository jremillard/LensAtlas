# Video camera lens with correcting plate, 9 elements, 6.27 mm, f/0.7

- lens: US5602682A/table-3
- source: US5602682A
- example: Table 3 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2708
- f_number: 0.7
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Aberration correcting plate
for interchangeable lens". It has 9 elements and 1 aspheric surface. The focal length is 6.2708 mm
at f/0.7, with a half field of 34.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.829 | 1.49 | 1.7725 / 49.6 | element 1 |
| 2 | 14.335 | 4.91 | air |  |
| 3 | -112.034 | 1.29 | 1.51633 / 64.1 | element 2 |
| 4 | 21.403 | 2.16 | air |  |
| 5 | 155.159 | 4.49 | 1.84666 / 23.8 | element 3 |
| 6 | -24.296 | 0.1 | air |  |
| 7 | 13.937 | 3.74 | 1.84666 / 23.8 | element 4 |
| 8 | 8.225 | 7.09 | air |  |
| 9 | infinity | 10.43 | air | stop |
| 10 | -75.16 | 6.36 | 1.7725 / 49.6 | element 5 |
| 11 | -18.342 | 0.1 | air |  |
| 12 | 52.875 | 1.49 | 1.84666 / 23.8 | element 6 |
| 13 | 12.314 | 9.11 | 1.7725 / 49.6 | element 7 |
| 14 | -78.843 | 0.1 | air |  |
| 15 | 14.223 | 6.36 | 1.6691 / 55.4 | element 8, asphere |
| 16 | 76.838 | 1.8 | air |  |
| 17 | -500 | 4.2 | 1.49782 / 66.8 | element 9 |
| 18 | 500 | 3.88 | air |  |
| 19 | infinity | 0.8 | 1.49782 / 66.8 | cover glass of the camera |
| 20 | infinity | 0.002416958 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -1.094E-05 | 1.2483E-07 | -1.9506E-09 | 9.7455E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_plate | focal length of surfaces 17 and 18 |  | -501.5 | mm | 0.2 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first eight elements are the lens of US5513045A, table 1. New is the plate behind it. It is
  for a black and white camera without the thick filter of a color camera, for which the lens is
  made. It is a weak negative lens; the patent prints -501.5 mm for it.
- The table of the patent has the stop between surfaces 8 and 9 without a number, so later surfaces
  count one more here. The 17.52 mm behind surface 8 go up to surface 10; the stop stands 10.43 mm
  in front of that. This follows from the focal length and from US5513045A.
- The paraxial focus falls on the back of the cover glass to within 0.004 mm.
- The cover glass is printed with the index 1.48782 in table 1 and 1.49782 in table 5, both with
  66.8. Used here: 1.49782.
- Both radii of the plate are printed as -500.000. Used here: +500.000 for the second one. Then its
  focal length is -501.5 mm as printed; as printed the plate would have no power.
- Table 3 prints only the plate; the rest comes from table 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
