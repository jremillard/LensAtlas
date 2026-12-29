# Compact projection television lens of three lenses, 103.305 mm F/1.04

- lens: US4690515A/embodiment-5
- source: US4690515A
- example: Embodiment 5, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 103.305
- f_number: 1.04
- half_field_deg: 28.0
- magnification: -0.126582
- wavelength_um: 0.546
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on the screen of a television set, by
Matsushita (Panasonic). It has only three lenses, so it is short: two that collect the light and one
close to the tube that flattens the field. The first and the last lens are plastic aspheres.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 546 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 974.7189 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.631 | 22.5 | 1.49294 | asphere |
| 2 | 262.07 | 43.71 | air | asphere |
| 3 | 182.454 | 11.3 | 1.66152 |  |
| 4 | -158.3 | 40.32 | air |  |
| 5 | -35.731 | 3.5 | 1.49294 | asphere |
| 6 | -231.986 | 12.5 | air | asphere |
| 7 | infinity | 11.3 | 1.50701 | front glass of the tube |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.226401 | -8.90561E-08 | 8.30701E-11 | -1.38306E-14 | 2.635E-18 |
| 2 | 0 | 4.33459E-07 | 1.55682E-10 | -1.15839E-14 | 4.64431E-18 |
| 5 | -0.396257 | -2.10108E-06 | 3.82498E-09 | -1.90113E-12 | 4.60694E-16 |
| 6 | -8.61001 | -1.71377E-06 | 1.56053E-09 | -5.26639E-13 | 5.87925E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103.305 | mm | 0.413 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- The patent prints the magnification as 7.9, from the tube to the screen. Here the light comes from
  the screen.
- Wavelength: the patent does not say it. The indices are those of the same makers' patent
  US4704009A for 546 nm.
- With this magnification the paraxial image lies 12.48 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- At the edge of the field the picture is blurred by several mm at 60 % of the aperture. Both
  embodiments 4 and 5 print the same terms for surface 6, so one of the two sets may be a copying
  mistake.
- The table was read by an AI from the text of the patent and traced before it was taken.
