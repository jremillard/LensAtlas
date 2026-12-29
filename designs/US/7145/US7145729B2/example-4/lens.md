# Wide projection lens with room for a folding mirror, 9.928 mm F/2.39, example 4

- lens: US7145729B2/example-4
- source: US7145729B2
- example: Example 4, Table 4, in text.md
- type: projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 9.92766
- f_number: 2.39
- magnification: -0.0133
- object_field_mm: 1611.4
- wavelength_um: 0.5461
- reading: AI

## Description

A very wide lens for flat televisions that project from behind, by 3M. The long space in its middle
holds a mirror that folds the light, and the light at the display is telecentric. The two lenses in
front are plastic aspheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 718.391 from surface 1.
- Stop: surface 9, diameter 16.464.
- Aperture: 16.464 mm diameter at the stop.
- Field: object heights up to 805.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.6475 | 5 | ACRYLIC | asphere |
| 2 | 17.4828 | 25.58 | air | asphere |
| 3 | -1053.437 | 6 | ACRYLIC | asphere |
| 4 | 27.742 | 35.79 | air | asphere |
| 5 | 186.96 | 16.04 | S-BAH27 |  |
| 6 | -34.217 | 3.1 | S-TIH1 |  |
| 7 | -60.335 | 31.48 | air |  |
| 8 | infinity | 24 | air |  |
| 9 | infinity | 5.84 | air | stop |
| 10 | -133.9 | 3 | S-BSL7 |  |
| 11 | -77.68 | 15.92 | air |  |
| 12 | -220.075 | 7.6 | S-FPL52 |  |
| 13 | -17.828 | 1.56 | S-LAH65 |  |
| 14 | -43.893 | 2.44 | air |  |
| 15 | 47.77 | 7.7 | S-PHM53 |  |
| 16 | -56.183 | 0.25 | air |  |
| 17 | 67.48 | 1.83 | S-LAH51 |  |
| 18 | 18.83 | 12 | S-FPL51 |  |
| 19 | -57.135 | 4 | air |  |
| 20 | infinity | 25 | S-BSL7 |  |
| 21 | infinity | 3 | air |  |
| 22 | infinity | 3 | FSL3 |  |
| 23 | infinity | 0.48073 | air |  |

The patent prints only names. Index at 546.1 nm: ACRYLIC 1.49378, S-BAH27 1.70557, S-TIH1 1.72310,
S-BSL7 1.51825, S-FPL52 1.45720, S-LAH65 1.80811, S-PHM53 1.60520, S-LAH51 1.79012, S-FPL51 1.49845,
FSL3 1.46618. All names but ACRYLIC are glasses of Ohara or Schott; their indices are from the
catalog and agree with the printed powers of the single lenses. The index of the plastic is
calculated from the printed powers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 7.3528E-07 | 4.7642E-10 | -4.1052E-13 | 1.098E-17 | 9.3193E-20 | -9.4722E-24 |
| 2 | -0.6 | -4.4618E-06 | -1.7205E-08 | 2.2879E-11 | -2.134E-14 | -7.7601E-17 | 5.6963E-20 |
| 3 | -112.6 | -1.8536E-05 | 3.4871E-09 | 1.6303E-11 | 9.0823E-15 | -1.9046E-17 | -3.3423E-21 |
| 4 | -0.4 | -1.4416E-05 | 2.2218E-08 | -2.0216E-12 | -1.12E-14 | 2.433E-16 | -4.1398E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.92766 | mm | 0.0397 | printed | Table 4 |
| magnification | magnification |  | -0.0133 |  | 0.0001 | printed | Table 4 |
| element_1 | power of a single lens | surfaces 1 and 2 | -0.025481 | 1/mm | 5.1e-05 | printed | Table 4 |
| element_2 | power of a single lens | surfaces 3 and 4 | -0.018301 | 1/mm | 3.7e-05 | printed | Table 4 |
| element_3 | power of a single lens | surfaces 5 and 6 | 0.023662 | 1/mm | 4.7e-05 | printed | Table 4 |
| element_4 | power of a single lens | surfaces 6 and 7 | -0.0086923 | 1/mm | 1.7e-05 | printed | Table 4 |
| element_5 | power of a single lens | surfaces 10 and 11 | 0.0028522 | 1/mm | 5.7e-06 | printed | Table 4 |
| element_6 | power of a single lens | surfaces 12 and 13 | 0.023846 | 1/mm | 4.8e-05 | printed | Table 4 |
| element_7 | power of a single lens | surfaces 13 and 14 | -0.026197 | 1/mm | 5.2e-05 | printed | Table 4 |
| element_8 | power of a single lens | surfaces 15 and 16 | 0.022786 | 1/mm | 4.6e-05 | printed | Table 4 |
| element_9 | power of a single lens | surfaces 17 and 18 | -0.029749 | 1/mm | 5.9e-05 | printed | Table 4 |
| element_10 | power of a single lens | surfaces 18 and 19 | 0.033346 | 1/mm | 6.7e-05 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen, 718.391 mm in front of surface 1. Its half diagonal is printed as 805.7
  mm; that of the display is 10.7 mm.
- Printed stop diameter: 16.464.
- The printed last distance is the best focus with the full aperture, not the paraxial image. The
  patent also prints a focal shift of -0.04800.
- The wide space in front of the stop is made for a mirror that folds the lens. The mirror is not in
  the table.
- The flat plates at the end are prisms and windows in front of the display.
- The table was read by an AI from the text of the patent and traced before it was taken.
