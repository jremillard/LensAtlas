# Bar code reader lens with strong color error, 7 elements

- lens: US5359185A/optical-string
- source: US5359185A
- example: Tables 1 to 8 in text.md
- type: bar code reader lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 32.866
- wavelength_um: 0.608
- reading: AI

## Description

A lens by Norand for reading bar codes at many distances without moving parts. It has a very large
color error along the axis, made on purpose: two equal triplets of FK54 and SF59 glass, almost
without power for blue light, and a single lens. Light of eight colors, one after the other, puts
the sharp plane at eight distances; the reader takes the picture that is sharp.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 608 nm.

## System

- Object at a distance of 152.4 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 12.744.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.436512 | FK54, element 1 |
| 2 | -14.28571 | 0.8 | air |  |
| 3 | 32.25806 | 0.5 | 1.948022 | SF59, element 2 |
| 4 | 10.51525 | 0.8 | air |  |
| 5 | 14.28571 | 1.5 | 1.436512 | FK54, element 3 |
| 6 | infinity | 1.5 | air |  |
| 7 | infinity | 1.5 | 1.436512 | FK54, element 4 |
| 8 | -14.28571 | 0.8 | air |  |
| 9 | 32.25806 | 0.5 | 1.948022 | SF59, element 5 |
| 10 | 10.51525 | 0.8 | air |  |
| 11 | 14.28571 | 1.5 | 1.436512 | FK54, element 6 |
| 12 | infinity | 50 | air |  |
| 13 | 16.20746 | 1.9 | 1.436512 | FK54, element 7 |
| 14 | -41.66667 | 27.0857 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

Refractive index at other wavelengths (Tables 2 to 8):

| material | 0.569 um | 0.585 um | 0.608 um | 0.626 um | 0.640 um | 0.660 um | 0.697 um |
|---|---|---|---|---|---|---|---|
| FK54 | 1.437486 | 1.437065 | 1.436512 | 1.436118 | 1.435832 | 1.435451 | 1.434819 |
| SF59 | 1.957063 | 1.953097 | 1.948022 | 1.944492 | 1.941977 | 1.938693 | 1.933422 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_569 | image distance, object 152.4 in front of surface 1 | wavelength 0.569 um | 27.5363 | mm | 0.17 | printed | Table 2 |
| image_distance_585 | image distance, object 152.4 in front of surface 1 | wavelength 0.585 um | 27.341 | mm | 0.17 | printed | Table 3 |
| image_distance_608 | image distance, object 152.4 in front of surface 1 | wavelength 0.608 um | 27.0857 | mm | 0.17 | printed | Table 4 (243.0857 - 216.0 for 0.608 um) |
| image_distance_626 | image distance, object 152.4 in front of surface 1 | wavelength 0.626 um | 26.9044 | mm | 0.17 | printed | Table 5 |
| image_distance_640 | image distance, object 152.4 in front of surface 1 | wavelength 0.640 um | 26.7736 | mm | 0.17 | printed | Table 6 |
| image_distance_660 | image distance, object 152.4 in front of surface 1 | wavelength 0.660 um | 26.601 | mm | 0.17 | printed | Table 7 |
| image_distance_697 | image distance, object 152.4 in front of surface 1 | wavelength 0.697 um | 26.3201 | mm | 0.17 | printed | Table 8 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives one table for each of eight wavelengths, all with the same shapes. The indices of
  the other wavelengths stand in the second table here.
- The patent gives positions along the axis and curvatures; the radius here is 1 divided by the
  curvature. The object lies at position 0, so it is 152.4 mm (6 inches) in front of surface 1.
- The image distances of the patent are 0.09 to 0.15 mm longer than the paraxial ones. The lens has
  spherical aberration; rays at a third to a half of the lens height come together at the printed
  distances.
- Table 1 (480 nm) is left out: it lists the index 1.435451 for FK54, which is the one of 660 nm in
  Table 7; the text below gives 1.440608390. Neither gives the printed image distance (29.9058 mm;
  calculated 30.20 and 29.01 mm).
- The "effective focal lengths" of the patent (23.3223 mm at 569 nm and so on) are not the focal
  length of this lens (about 32 mm). They follow from 1/f = 1/152.4 + 1/image distance, to all
  printed digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
