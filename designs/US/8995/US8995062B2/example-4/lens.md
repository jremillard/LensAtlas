# Compact projection lens f/1.51, 11 mm

- lens: US8995062B2/example-4
- source: US8995062B2
- example: Tables 10 to 12 in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.43763
- f_number: 1.510359
- wavelength_um: 0.5876
- reading: AI

## Description

Compact projection lens for liquid crystal on silicon displays, five lenses and a prism with two
aspheric faces. By 3M Innovative Properties Company, from the patent "Projection lens for projection
display systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 554.5 from surface 1.
- Stop: surface 4.
- Aperture: 5.8 mm diameter at the stop.
- Field: image heights up to 4.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.645 | 2.8 | 1.8348 / 42.7 | S-LAH55, element 1 |
| 2 | 185.8313 | 0.8 | 1.48749 / 70.23 | S-FSL5, cemented, element 2 |
| 3 | 3.6343 | 2 | air |  |
| 4 | infinity | 1.65 | air | stop |
| 5 | -4.8128 | 0.6 | 1.84665 / 23.77 | S-TIH53, element 3 |
| 6 | 13.54 | 3.8 | 1.88299 / 40.75 | S-LAH58, cemented, element 4 |
| 7 | -7.1681 | 0.3 | air |  |
| 8 | 18.2242 | 3.8 | 1.49167 / 57.44 | ACRYLIC, element 5, asphere |
| 9 | -13.149 | 2.869636 | air | asphere |
| 10 | 49.1676 | 12 | 1.4948 / 58 | WF100, element 6, asphere |
| 11 | -7.8868 | 1.81 | air | asphere |
| 12 | infinity | 0.63 | 1.51633 / 64.12 | S-BSL7, element 7 |
| 13 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 1.198 | -2.07372E-04 | 2.905334E-06 | -3.700038E-07 | 7.6212144E-09 | -8.635933E-12 | 9.958937E-13 |
| 9 | 1.198 | 4.274991E-05 | -7.138982E-06 | 2.373235E-07 | -1.047015E-08 | 1.56721E-10 | 1.446977E-12 |
| 10 | -76 | 1.698438E-04 | -1.482288E-05 | 5.716697E-07 | -2.080512E-08 | 4.633158E-10 | -3.679977E-12 |
| 11 | -11.953 | -2.0821456E-03 | 3.5165299E-04 | -2.94421E-05 | 1.3350247E-06 | -3.1413165E-08 | 3.0056713E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | object at infinity | 11.43763 | mm | 0.069 | printed | Tables 10 to 12 in text.md |
| image | distance of the image from the last surface | object at the printed distance | 0 | mm | 0.25 | printed | Tables 10 to 12 in text.md |
| m | magnification | object at the printed distance | -0.02022491 |  | 0.00012 | printed | Tables 10 to 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed values hold at 525 nm. With the catalog glasses at 525 nm the calculation gives them
  to four digits: focal length 11.4376 mm, magnification -0.0202249. The table here has the index at
  the d line, so the focal length is slightly longer.
- The object is the screen, the image is the display. The table names glasses and plastics; the
  numbers come from the makers' catalogs.
- The material WF100 is in no catalog at hand. Index 1.4976 at 525 nm follows from the printed focal
  length and magnification; the Abbe number is a guess (58).
- The table was read by an AI from the text of the patent and traced before it was taken.
