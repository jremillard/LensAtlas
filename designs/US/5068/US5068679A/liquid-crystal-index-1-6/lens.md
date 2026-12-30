# Camera lens, 5 elements, 31.765 mm

- lens: US5068679A/liquid-crystal-index-1-6
- source: US5068679A
- example: Data of the embodiment, liquid crystal lens at 1.6 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.765
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus that focuses without moving anything, from the patent "Imaging system for
macrophotography". A very thin lens of liquid crystal stands behind the stop. A voltage changes its
index, and the camera focuses from 1 m down to 22 cm. A second layer of liquid crystal serves as an
additional stop for flash pictures close by.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 316.393 from surface 1.
- Stop: surface 5.
- Aperture: 1.862 mm diameter at the stop.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.928 | 2.657 | 1.6968 / 55.5 | element 1 |
| 2 | 32.438 | 1.043 | air |  |
| 3 | -52.226 | 1.022 | 1.7552 / 27.5 | element 2 |
| 4 | 24.328 | 1.533 | air |  |
| 5 | infinity | 0.269 | air | stop |
| 6 | infinity | 0.48 | 1.5 / 57.5 | glass plate |
| 7 | 32.786 | 0.02 | 1.6 / 27.5 | liquid crystal, element 3 |
| 8 | infinity | 0.5 | 1.5 / 57.5 | glass plate |
| 9 | infinity | 0.1 | air |  |
| 10 | 21.906 | 4.831 | 1.6237 / 47.1 | element 4 |
| 11 | -29.369 | 6.175 | air |  |
| 12 | -7.218 | 2.044 | 1.4922 / 57.5 | element 5 |
| 13 | -14.761 | 16.53233 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 2.6946E-05 | -9.2516E-07 | 1.0629E-08 | 6.4435E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.765 | mm | 0.127 | printed | Data of the embodiment, liquid crystal lens at 1.6 in text.md |
| bf_infinity | paraxial focus from the last surface | object at infinity | 12.91 | mm | 0.06 | printed | table in text.md |
| image_distance | paraxial image from the last surface | object at the printed distance | 16.533 | mm | 0.03 | printed | follows from the printed object-to-image distance, see the notes |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The liquid crystal lens has an index from 1.5 to 1.7. This file is for 1.6; the other two printed
  settings are in the folders beside it. The Abbe number is printed "30 to 25" and taken as 27.5
  here.
- The object distance follows from the printed distance of 353.6 mm between object and image. In all
  three settings the image then falls 16.53 mm behind the last surface, so the camera needs no
  moving lens. This proves the table.
- The printed stop radii (1.554, 0.931 and 0.589 mm) are the best ones for a flash with guide number
  10.
- Axis light at the full opening of f/2.8 was traced too.
- The table was read by an AI from the text of the patent and traced before it was taken.
