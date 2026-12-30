# Camera lens, 11 elements, 1.42 mm, f/1.86

- lens: US12422738B2/camera-lens
- source: US12422738B2
- example: Camera lens, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.42
- f_number: 1.86
- half_field_deg: 49.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fujifilm from the patent "Projection apparatus". It has 11 elements with 2 aspheric
surfaces. The focal length is 1.42 mm at f/1.86, with a half field of 49.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 193.41 from surface 1.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.254 | 0.17 | 1.95375 / 32.3 |  |
| 2 | 2.261 | 0.46 | air |  |
| 3 | 3.219 | 0.21 | 1.91083 / 35.3 |  |
| 4 | 1.842 | 0.55 | air |  |
| 5 | 4.864 | 0.27 | 1.58135 / 59.4 | asphere |
| 6 | 1.609 | 0.69 | air | asphere |
| 7 | infinity | 0.62 | 1.48749 / 70.4 |  |
| 8 | 2.354 | 0.24 | air |  |
| 9 | 3.731 | 0.91 | 1.60342 / 38.0 |  |
| 10 | -19.501 | 0.03 | air |  |
| 11 | 4.881 | 1.13 | 1.62005 / 36.4 |  |
| 12 | -3.763 | 1.1 | air |  |
| 13 | infinity | 0.69 | air | stop |
| 14 | -7.201 | 0.51 | 1.95375 / 32.3 |  |
| 15 | 2.844 | 0.74 | 1.53775 / 74.7 |  |
| 16 | -2.844 | 0.03 | air |  |
| 17 | 10.538 | 0.92 | 1.53775 / 74.7 |  |
| 18 | -1.984 | 0.32 | 1.91083 / 35.3 |  |
| 19 | -4.095 | 0.03 | air |  |
| 20 | 8.543 | 1.14 | 1.48749 / 70.4 |  |
| 21 | -3.805 | 1.71 | air |  |
| 22 | infinity | 0.17 | 1.5168 / 64.2 | plane plate |
| 23 | infinity | 1.513547 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | -4.1122927E-17 | 1.8552331E-01 | -3.1067278E-01 | 4.0347351E-01 | -2.2465502E-01 | -2.922905E-01 | 4.2544849E-01 | 7.9157097E-02 | -3.758914E-01 | 7.5064048E-02 | 1.7764984E-01 | -7.0498683E-02 | -4.6612856E-02 | 2.4442851E-02 | 6.397838E-03 | -3.9704749E-03 | -3.5837484E-04 | 2.5111309E-04 |
| 6 | 0 | 7.8133561E-16 | 2.2184976E-01 | -4.8495901E-01 | 5.7507169E-01 | -8.9170876E-02 | -5.8340606E-01 | 2.1751768E-01 | 4.7938719E-01 | -2.3986054E-01 | -2.2644574E-01 | 1.2283037E-01 | 6.6409872E-02 | -3.3505133E-02 | -1.2804657E-02 | 4.710739E-03 | 1.6102872E-03 | -2.6910045E-04 | -1.005547E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.42 | mm | 0.00568 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
