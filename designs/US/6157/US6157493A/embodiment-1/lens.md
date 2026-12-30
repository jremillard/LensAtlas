# Zoom lens, 11 elements, 1 to 9.8 mm, f/2.8 to 3.2

- lens: US6157493A/embodiment-1
- source: US6157493A
- example: Tables 1 to 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.8
- f_number: 2.8 to 3.2
- half_field_deg: 29.5 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 1 to 9.8 mm at f/2.8 to 3.2, with a half field of 29.5 to 3.1 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.8 | 29.5 | 0.2563 | 3.7075 | 1.0208 | 1.2088 | 0.3802223 |
| 2 | 4.68 | not given | not given | 2.699 | 1.2648 | 0.3689 | 1.8608 | 0.3800725 |
| 3 | 9.8 | 3.2 | 3.1 | 3.5153 | 0.4485 | 1.0809 | 1.1488 | 0.3799778 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3103 | 0.2733 | 1.84666 / 23.8 | element 1 |
| 2 | 4.7275 | 1.0221 | 1.6968 / 55.5 | element 2 |
| 3 | -65.9617 | 0.0641 | air |  |
| 4 | 4.4615 | 0.6542 | 1.8042 / 46.5 | element 3 |
| 5 | 12.8156 | d5 | air |  |
| 6 | 5.6104 | 0.1922 | 1.835 / 43 | element 4 |
| 7 | 1.3056 | 0.5485 | air |  |
| 8 | -1.8182 | 0.1922 | 1.8061 / 40.7 | element 5 |
| 9 | 1.3423 | 0.4565 | 1.84666 / 23.8 | element 6 |
| 10 | -9.8497 | d10 | air |  |
| 11 | infinity | 0.3204 | air | stop |
| 12 | 2.2842 | 0.6893 | 1.58913 / 61.3 | element 7, asphere |
| 13 | -4.8055 | 0.2883 | 1.84666 / 23.8 | element 8 |
| 14 | 37.3006 | d14 | air |  |
| 15 | 6.4195 | 0.498 | 1.58913 / 61.3 | element 9 |
| 16 | -2.6213 | d16 | air | asphere |
| 17 | infinity | 0.1922 | 1.62004 / 36.3 | element 10 |
| 18 | 0.9611 | 0.7208 | 1.62041 / 60.3 | element 11 |
| 19 | infinity | 0.3 | air |  |
| 20 | infinity | 0.6223 | 1.5168 / 64.2 | filter |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | 0 | -1.686E-02 | 5.332E-04 |
| 16 | 0 | 2.614E-02 | 7.163E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Tables 1 to 4 in text.md |
| f_2 | focal length | position 2 | 4.68 | mm | 0.004 | printed | Tables 1 to 4 in text.md |
| f_3 | focal length | position 3 | 9.8 | mm | 0.004 | printed | Tables 1 to 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed lengths are for a focal length of 1 at the wide end.
- The patent does not print the space between the last lens and the filter. It is set to 0.3 here;
  it changes neither the focal lengths nor the sharpness on the axis much. With it the picture lies
  at the same place in all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
