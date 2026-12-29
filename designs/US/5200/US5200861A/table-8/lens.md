# Wide-angle projection lens with even light, 35 mm, F/2

- lens: US5200861A/table-8
- source: US5200861A
- example: Table 8, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 35.0
- f_number: 2.0
- half_field_deg: 34.6
- magnification: -0.03192
- wavelength_um: 0.54607
- reading: AI

## Description

A wide-angle lens by U.S. Precision Lens, from the patent "Lens systems". It copies a picture, for
example of a small liquid crystal display, on a large screen, or the other way round. Two bent
lenses with their hollow sides towards each other stand on both sides of the stop, and stronger
lenses follow. On the short side all beams come in straight (telecentric), as such displays need it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1085.063 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.5354 | 7 | 1.49354 / 57.34 | asphere |
| 2 | 16.2348 | 6.77 | air | asphere |
| 3 | infinity | 4.2009 | air | stop |
| 4 | -13.243 | 7 | 1.49354 / 57.34 | asphere |
| 5 | -20.735 | 0.5 | air | asphere |
| 6 | -264.5262 | 7 | 1.79014 / 43.71 |  |
| 7 | -28.3891 | 5.153 | air |  |
| 8 | -2892.494 | 18 | 1.59142 / 61.03 |  |
| 9 | -21.8366 | 2 | 1.81264 / 25.27 |  |
| 10 | -150.073 | 11.8696 | air |  |
| 11 | 40.1802 | 16 | 1.49354 / 57.34 | asphere |
| 12 | -60.3706 | 29.4427 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.2425E-05 | 2.6497E-07 | -7.3671E-09 | 1.0326E-10 | -6.0311E-13 | 1.3583E-15 |
| 2 | 0 | 7.4007E-05 | 1.173E-06 | -5.0579E-10 | -3.2124E-11 | -3.639E-13 | 1.4851E-14 |
| 4 | 0 | -6.1098E-05 | 4.4763E-07 | -1.3943E-08 | 1.3806E-11 | 1.6313E-12 | -2.128E-14 |
| 5 | 0 | -3.2058E-05 | -2.8361E-07 | 6.9455E-09 | -1.0114E-10 | 6.2754E-13 | -1.588E-15 |
| 11 | 0 | -4.96E-06 | -3.358E-10 | -3.8429E-12 | 9.2244E-15 | -3.6573E-18 | -5.9097E-21 |
| 12 | 0 | 6.1384E-06 | -7.0862E-09 | 2.5922E-12 | 2.8554E-15 | 3.7778E-18 | -9.4612E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.07 | printed | Table 16 |
| magnification | magnification |  | -0.03192 |  | 0.000128 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: not printed. It follows from the printed magnification.
- Stop: Table 17 prints its distance from surface 1, 13.77 mm.
- The last distance of the table is the best place for the picture, a little off the paraxial focus.
  So the paraxial image distance is compared only where both are close, with a tolerance for that.
- The table was read by an AI from the text of the patent and traced before it was taken.
