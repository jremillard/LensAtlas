# Eyepiece of a single-lens reflex finder, behind a pentaprism, 4 elements, 73.4 to 76.6 mm

- lens: US9753271B2/example-2
- source: US9753271B2
- example: Example 2, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 73.4 to 76.6
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece of a single-lens reflex finder, behind a pentaprism by Nikon from the patent "Eyepiece
lens, viewfinder optical system and optical apparatus equipped with the same, and method for
manufacturing eyepiece lens". It has 4 elements with 1 aspheric surface. The focal length is 73.4 to
76.6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic constant as K where 1+K stands in the usual formula (1 is a sphere).
  Here 1 is subtracted.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter 10.
- Field: not given in the text.
- Image plane: the focal plane plate, at the printed distance (the last thickness).

| position | focal length | object distance | d1 | d3 | d5 |
|---|---|---|---|---|---|
| 1 | 73.4 | -1000 | 22 | 2.8 | 2.7 |
| 2 | 70.7 | -333.333 | 22 | 5 | 0.5 |
| 3 | 76.6 | 1000 | 22 | 0.4 | 5.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air | stop |
| 2 | -18.069 | 4.93 | 1.90366 / 31.27 |  |
| 3 | -25.552 | d3 | air |  |
| 4 | 104.236 | 5.4 | 1.7555 / 55.10 |  |
| 5 | -27.121 | d5 | air | asphere |
| 6 | -56.134 | 2.82 | 2.00069 / 25.45 |  |
| 7 | -1159.197 | 0.25 | air |  |
| 8 | infinity | 110.53 | 1.5168 / 64.10 | plane plate |
| 9 | infinity | 1.3 | air |  |
| 10 | 65.035 | 4.7 | 1.56883 / 56.34 |  |
| 11 | infinity | 2 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -0.5016 | 4.6337E-06 | 5.1922E-09 | -1.1396E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 73.4 | mm | 0.294 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 70.7 | mm | 0.283 | printed | lens table in text.md |
| f_3 | focal length | position 3 | 76.6 | mm | 0.306 | printed | lens table in text.md |
| image_1 | distance of the focal plane plate from the last surface | position 1, light from the object distance given above | 2 | mm | 0.808 | printed | lens table in text.md |
| image_2 | distance of the focal plane plate from the last surface | position 2, light from the object distance given above | 2 | mm | 0.749 | printed | lens table in text.md |
| image_3 | distance of the focal plane plate from the last surface | position 3, light from the object distance given above | 2 | mm | 0.879 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the focal plane plate to the eye. Here the lens is turned round
  and the light goes from the eye to the focal plane plate, as is usual for calculating eyepieces,
  so the focal plane plate is the picture. Radii and aspheric terms have the other sign. Surface n
  here is surface 12 - n of the patent counted from the focal plane plate.
- Set for an eye that looks at a picture at -1, -3, +1 dioptres, so the light from the eye runs
  together (negative numbers) or apart (positive ones) at that distance: a negative object distance
  is a point on the side of the lens.
- The stop is the pupil of the eye.
- The table repeats the row d9 (2.8, 5.0, 0.4) as d11, the distance of the eye. That is a misprint.
  22 mm is taken here, between the values of Example 1; with it the light leaves at the printed
  dioptres.
- The table was read by an AI from the text of the patent and traced before it was taken.
