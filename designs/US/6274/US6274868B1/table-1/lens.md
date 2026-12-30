# Infrared scanning camera optics of an aircraft turret, behind the scan mirror, f = 50 mm

- lens: US6274868B1/table-1
- source: US6274868B1
- example: Table I, Basic Airkit
- type: infrared lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.65
- wavelength_um: 10.0
- reading: AI

## Description

The part that all versions of an infrared camera of the US Army share. The light comes from the
scanning mirror. Three lenses make a first picture, a small mirror turns the light, and two more
lenses and a cold stop send it to the cooled detector. Different telescopes can be set in front.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names the materials only. The indexes here are the usual ones at 10 um: germanium
  4.0031, gallium arsenide 3.2778, zinc selenide 2.4065, zinc sulfide 2.2002.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.1751 | 8.1077 | 3.2778 | GaAs |
| 2 | 183.4726 | 7.6886 | air | asphere |
| 3 | 41.5221 | 11.7856 | 3.2778 | GaAs, asphere |
| 4 | 26.5557 | 59.7535 | air |  |
| 5 | -56.913 | 13.0404 | 3.2778 | GaAs, asphere |
| 6 | -37.9959 | 45.4762 | air |  |
| 7 | 51.3128 | 2.3597 | 2.2002 | ZnS, asphere |
| 8 | 19.1694 | 1.9533 | air |  |
| 9 | 23.683 | 3.3579 | 3.2778 | GaAs |
| 10 | 74.7067 | 4.9454 | air | asphere |
| 11 | infinity | 1.016 | 4.0031 | germanium, window |
| 12 | infinity | 0 | air |  |
| 13 | infinity | 12.4841 | air | cold stop |
| 14 | infinity | 0.508 | 4.0031 | germanium, filter |
| 15 | infinity | 9.8552 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -8.34939E-07 | 1.88135E-09 | -4.11252E-12 | 3.33013E-15 |
| 3 | 0 | -1.63317E-06 | -2.69587E-09 | 1.1111E-11 | -3.21994E-14 |
| 5 | 0 | -4.5752E-06 | 2.38032E-09 | -6.5616E-12 | 5.07377E-15 |
| 7 | 0 | 2.13285E-05 | 4.71215E-09 | 8.89595E-11 | -5.00957E-13 |
| 10 | 0 | 1.19285E-05 | -1.12596E-08 | 1.91841E-10 | -1.16197E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image |  | 9.8552 | mm | 0.2 | printed | Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives inches. They are converted to mm here.
- The system is unfolded. Two flat mirrors turn the light by 90 degrees, the scan mirror in front of
  surface 1 and the interlace mirror between the surfaces 6 and 7. Therefore the first six radii
  have the other sign than in the patent, and so have their aspheric terms.
- The patent gives the focal length for the camera with the wide-angle telescope (0.62x) only, 1.23
  inches. Divided by 0.62 this is 1.984 inches; the table gives 1.980.
- The aspheric terms are proved by tracing: without them the picture is not sharp beside the axis,
  with them the spots are smaller than 0.01 mm.
- Aperture: F/1.65 is printed as the fastest one. The text also shows results for F/3.16.
- The table was read by an AI from the text of the patent and traced before it was taken.
