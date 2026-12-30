# Projection television lens, 106.287 mm F/1.15, embodiment 5

- lens: US4704009A/embodiment-5
- source: US4704009A
- example: Fifth embodiment, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 106.287
- f_number: 1.15
- half_field_deg: 28.9
- magnification: -0.13
- wavelength_um: 0.546
- reading: AI

## Description

A lens that throws the picture of a cathode ray tube on the screen of a television set, by
Matsushita (Panasonic). It has four lenses in three groups: a weak plastic lens on the side of the
screen, two strong ones in the middle, and one close to the tube that flattens the field. Aspheres
on the plastic lenses give the large aperture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 546 nm, the wavelength of the patent.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 859.6795 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image: surface 10, sphere with the radius -2350.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5140.17 | 7 | 1.49383 | asphere |
| 2 | 858.704 | 120 | air | asphere |
| 3 | 69.308 | 24.22 | 1.49383 | asphere |
| 4 | 961.584 | 8.77 | air | asphere |
| 5 | 355.946 | 15.4 | 1.59143 |  |
| 6 | -187.109 | 62.81 | air |  |
| 7 | -60 | 4 | 1.49383 | asphere |
| 8 | 4498.121 | 18.6 | air | asphere |
| 9 | infinity | 11.3 | 1.50701 | face plate of the tube |
| 10 | -2350 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -76496.5 | 2.85526E-08 | 7.30268E-12 | -1.18634E-15 | 3.15567E-20 |
| 2 | 99.9223 | 7.95969E-08 | 3.56754E-11 | -7.05636E-15 | 7.57821E-19 |
| 3 | -0.151018 | -5.85677E-08 | 1.78349E-11 | -1.42113E-14 | 2.87506E-18 |
| 4 | -1014.5 | 5.14373E-07 | 5.0868E-12 | -2.10352E-15 | 2.43371E-18 |
| 7 | 0.172768 | -3.46249E-06 | 2.11443E-09 | -1.03361E-12 | 9.83104E-17 |
| 8 | 0 | -1.11968E-06 | 8.40665E-10 | -2.75243E-13 | 3.50564E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 106.287 | mm | 0.425 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the screen. The patent does not print its distance. It is calculated from the
  magnification.
- With this magnification the paraxial image lies 11.51 behind the last surface. The table ends at
  11.3. The magnification is printed with few digits, and the best focus of such a fast lens is not
  the paraxial one.
- The table was read by an AI from the text of the patent and traced before it was taken.
