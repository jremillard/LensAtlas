# Correcting lenses for a three-color prism camera, with an asphere, 54 mm f/1.4

- lens: US6215597B1/table-3
- source: US6215597B1
- example: Tables 3 to 5 in text.md
- type: multispectral camera lens
- elements: 5
- surfaces: sphere, even asphere, ideal lens
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 1.4
- wavelength_um: 0.55
- reading: AI

## Description

A camera by Duncan Technologies that takes three pictures of the same view in green, red and near
infrared light, for example of fields from the air. A prism behind an ordinary photographic lens
parts the colors. A weak lens in front of the prism and one before each sensor give the three
pictures the same size and take away the blur of the thick prism. The photographic lens is an ideal
lens of 60 mm in the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 550 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 42.8.
- Field: image heights up to 3.56.
- Image plane at the printed distance, the last thickness.

| position | wavelength (um) | d6 | d8 |
|---|---|---|---|
| 1 | 0.55 | 0.0683 | 5.765 |
| 2 | 0.63 | 0 | 5.7797 |
| 3 | 0.85 | 0.2713 | 5.3651 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | ideal lens | infinity | 25 | air | focal length 60 |
| 2 | sphere | 77.52 | 2.5 | 1.517 / 64.17 |  |
| 3 | sphere | infinity | 1.5 | air |  |
| 4 | sphere | infinity | 28.17 | 1.603 / 38.03 | color separating prism |
| 5 | sphere | infinity | 2 | 1.785 / 25.76 | trim filter |
| 6 | sphere | infinity | d6 | air |  |
| 7 | sphere | infinity | 2 | 1.785 / 25.76 |  |
| 8 | even asphere | 44.039 | d8 | air | asphere |

Materials are the refractive index at the d line and the Abbe number.

| surface | K | A2 | A4 |
|---|---|---|---|
| 8 | -0.9846 | 4E-04 | 1.3385E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | paraxial distance of the image from surface 8 | position 1, wavelength 0.55 um | 5.765 | mm | 0.2 | printed | D8 in Table 5, text.md |
| image_distance_2 | paraxial distance of the image from surface 8 | position 2, wavelength 0.63 um | 5.7797 | mm | 0.2 | printed | D8 in Table 5, text.md |
| image_distance_3 | paraxial distance of the image from surface 8 | position 3, wavelength 0.85 um | 5.3651 | mm | 0.2 | printed | D8 in Table 5, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heads of the columns V and N are exchanged in the patent: the first number is the index.
- The calculated image lies 0.15 to 0.19 mm behind the printed plane in all three colors; the rays
  of the whole aperture meet there within 0.05 mm. The patent does not explain the difference. The
  change from color to color agrees within 0.04 mm.
- The printed image sizes, 7.12 to 7.13 mm for green and red and 7.06 to 7.09 mm for infrared, are
  taken as the full size of the picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
