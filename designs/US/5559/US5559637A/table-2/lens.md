# Optics of a virtual-reality helmet with an intermediate picture, 5 plastic lenses, field 60 degrees, f = 15 mm

- lens: US5559637A/table-2
- source: US5559637A
- example: Table 2, Example 2
- type: eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 3.0
- half_field_deg: 30.0
- wavelength_um: 0.5461
- reading: AI

## Description

An eyepiece with a relay by Corning for a helmet display. The table runs from the eye to the small
screen. 5 lenses of acrylic and styrene form a first picture near the thick field lens and carry it
on to the screen. A thick lens with a wavy aspheric form next to the screen flattens the picture
without a strong negative lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indexes are for the e line (546.1 nm). The patent gives the glass codes 491570 and 595308.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 20 | air | pupil of the eye, stop |
| 2 | -18.1187 | 8 | 1.491 / 57.0 | 491570 |
| 3 | -14.7612 | 64.32226 | air | asphere |
| 4 | 119.263 | 5 | 1.491 / 57.0 | 491570, Fresnel surface |
| 5 | -40.9946 | 114.3322 | air | Fresnel surface, asphere |
| 6 | 15.5581 | 11 | 1.491 / 57.0 | 491570 |
| 7 | -23.5326 | 1.38349 | air | asphere |
| 8 | -24.6896 | 2 | 1.595 / 30.8 | 595308, asphere |
| 9 | -83.0367 | 12.84186 | air |  |
| 10 | 258.1861 | 5 | 1.491 / 57.0 | 491570, asphere |
| 11 | -11.3889 | 8.7229 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.1704E-05 | -3.6411E-07 | 1.3398E-10 | 4.1023E-12 | 1.179E-14 | -4.1968E-17 |
| 5 | 0 | 3.0781E-07 | 4.4689E-10 | 2.3489E-12 | 1.7847E-15 | -4.0405E-18 | 1.4447E-21 |
| 7 | -3 | 1.4779E-05 | -2.0056E-07 | -4.8487E-10 | -6.9824E-12 | -1.051E-13 | -8.4476E-16 |
| 8 | 0 | 2.075E-06 | -1.2019E-06 | 4.6685E-09 | 7.2707E-11 | -3.4242E-13 | -1.3501E-14 |
| 10 | 4.9135 | -6.8936E-04 | 3.8754E-07 | 1.5668E-08 | 3.1562E-10 | -3.0903E-12 | -9.3135E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length, negative because of the intermediate picture |  | -15 | mm | 0.06 | printed | below the table |
| length | distance from the eye to the screen |  | 252.603 | mm | 1.01 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed back focal length is the distance to the screen at the best focus, not the paraxial
  one, so it is only the last thickness here.
- Surfaces 4 and 5 are printed with the mark f for Fresnel.
- The table was read by an AI from the text of the patent and traced before it was taken.
