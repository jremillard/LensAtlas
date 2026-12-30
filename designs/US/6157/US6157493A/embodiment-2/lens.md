# Zoom lens, 12 elements, 1 to 10 mm, f/2.8 to 3.2

- lens: US6157493A/embodiment-2
- source: US6157493A
- example: Tables 5 to 8 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 2.8 to 3.2
- half_field_deg: 27.9 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 1 to 10 mm at f/2.8 to 3.2, with a half field of 27.9 to 2.9 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.8 | 27.9 | 0.2415 | 3.689 | 1.0606 | 1.2686 | 0.4181205 |
| 2 | 4.93 | not given | not given | 2.7414 | 1.1891 | 0.3786 | 1.9506 | 0.4183362 |
| 3 | 10 | 3.2 | 2.9 | 3.5078 | 0.4227 | 1.0205 | 1.3087 | 0.4182788 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.0269 | 0.2559 | 1.7552 / 27.5 | element 1 |
| 2 | 5.6609 | 1.1602 | 1.5168 / 64.2 | element 2 |
| 3 | -49.6756 | 0.0453 | air |  |
| 4 | 5.3331 | 0.8333 | 1.5168 / 64.2 | element 3 |
| 5 | 45.2429 | 0.0453 | air |  |
| 6 | 4.6054 | 0.6006 | 1.5168 / 64.2 | element 4 |
| 7 | 10.8285 | d7 | air |  |
| 8 | 5.5912 | 0.1811 | 1.835 / 43 | element 5 |
| 9 | 1.3122 | 0.5855 | air |  |
| 10 | -1.6928 | 0.1359 | 1.7859 / 43.9 | element 6 |
| 11 | 1.3974 | 0.4664 | 1.84666 / 23.8 | element 7 |
| 12 | -10.4179 | d12 | air |  |
| 13 | infinity | 0.3019 | air | stop |
| 14 | 2.7424 | 0.5637 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -1.2558 | 0.2717 | 1.834 / 37.3 | element 9 |
| 16 | -4.8511 | d16 | air |  |
| 17 | 7.3418 | 0.6198 | 1.58913 / 61.3 | element 10 |
| 18 | -2.6349 | d18 | air | asphere |
| 19 | infinity | 0.1811 | 1.62004 / 36.3 | element 11 |
| 20 | 0.9057 | 0.6793 | 1.62041 / 60.3 | element 12 |
| 21 | infinity | 0.3 | air |  |
| 22 | infinity | 0.5865 | 1.5168 / 64.2 | filter |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | 0 | 4.01E-03 | 1.039E-02 |
| 18 | 0 | 2.258E-02 | 1.981E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Tables 5 to 8 in text.md |
| f_2 | focal length | position 2 | 4.93 | mm | 0.004 | printed | Tables 5 to 8 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.004 | printed | Tables 5 to 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed lengths are for a focal length of 1 at the wide end.
- The patent does not print the space between the last lens and the filter. It is set to 0.3 here;
  it changes neither the focal lengths nor the sharpness on the axis much. With it the picture lies
  at the same place in all three positions.
- The index of the glass of radius 6 is printed as 1.52680. It is taken as 1.51680: the Abbe number
  64.2 is that of the glass 1.51680 in the same table, and only so do the three printed focal
  lengths follow and does the picture stay in one place.
- The Abbe number of the first glass is printed as 17.5. It is taken as 27.5, as embodiment 3 prints
  it for the same index.
- The table was read by an AI from the text of the patent and traced before it was taken.
