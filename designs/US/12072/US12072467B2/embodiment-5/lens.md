# Wide-angle lens, 6 elements, 0.916 mm, f/1.99

- lens: US12072467B2/embodiment-5
- source: US12072467B2
- example: Embodiment 5, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.916
- f_number: 1.99
- half_field_deg: 110
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by NIDEC SANKYO CORPORATION from the patent "Wide-angle lens". It has 6 elements
and seven aspheric surfaces. The focal length is 0.916 mm at f/1.99, with a half field of 110
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 110 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.747 | 1.825 | 1.871 / 40.5 | element 1 |
| 2 | 2.8 | 1.61 | air |  |
| 3 | 16.372 | 0.6 | 1.544 / 56.4 | element 2, asphere |
| 4 | 1.035 | 1.031 | air | asphere |
| 5 | 9.056 | 1.657 | 1.635 / 24.2 | element 3, asphere |
| 6 | -2.5 | 0.198 | air | asphere |
| 7 | infinity | 0.08 | air | stop |
| 8 | 6.89 | 1.24 | 1.697 / 46.3 | element 4 |
| 9 | -2.42 | 0.08 | air |  |
| 10 | -6.069 | 0.5 | 1.635 / 24.2 | element 5, asphere |
| 11 | 1.038 | 2.039 | 1.544 / 56.4 | element 6, asphere |
| 12 | -1.824 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | air | infrared cut filter |
| 14 | infinity | 0.77 | air |  |
| 15 | infinity | 0.4 | air | cover of the sensor |
| 16 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.53171E-03 | 3.81158E-05 | -1.57431E-06 | 0 |
| 4 | -0.719725 | -2.42022E-03 | 2.31813E-03 | -1.86552E-03 | -8.06233E-05 |
| 5 | 0 | -2.31363E-02 | -1.17825E-02 | 7.06376E-04 | 2.77933E-04 |
| 6 | 0 | 5.19543E-03 | -8.82307E-03 | 5.90711E-03 | -4.96802E-04 |
| 10 | 0 | -3.23941E-02 | 9.17858E-04 | -5.78297E-04 | 3.33571E-04 |
| 11 | -0.837146 | 4.1325E-02 | -5.89492E-02 | 1.987E-02 | -4.93299E-05 |
| 12 | -1.1907 | 2.36439E-02 | -4.06015E-04 | 1.37032E-03 | 3.42468E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.916 | mm | 0.00366 | printed | table 6 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.665 | mm | 0.0373 | printed | table 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -2.06 | mm | 0.0165 | printed | table 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 3.268 | mm | 0.0261 | printed | table 6 in text.md |
| f_element4 | focal length of element 4 in air |  | 2.719 | mm | 0.0218 | printed | table 6 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.359 | mm | 0.0109 | printed | table 6 in text.md |
| f_element6 | focal length of element 6 in air |  | 1.624 | mm | 0.013 | printed | table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints no index for the filter and the cover. As printed the light focuses 0.238 mm in
  front of the image plane. With glass of index 1.517 there it focuses 0.0703 mm behind the last
  surface; the table prints 0.07 mm.
- The light comes from more than 90 degrees to the axis at the edge of the field. Rays were traced
  up to 80 degrees: with that glass the blur is at most 2.5 micrometers.
- The table was read by an AI from the text of the patent and traced before it was taken.
