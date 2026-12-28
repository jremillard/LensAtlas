# Wide-angle lens, 6 elements, 4.853 mm, f/1.7

- lens: US9829679B2/embodiment-4
- source: US9829679B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.853
- f_number: 1.7
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.853 mm at
f/1.7, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 17.61093889 | 1.3 | 1.544 / 55.96 | element 1, asphere |
| 3 | -4.713891104 | 0 | air | asphere |
| 4 | infinity | 0.13 | air |  |
| 5 | 5.339522814 | 0.35 | 1.642 / 22.46 | element 2, asphere |
| 6 | 2.78056208 | 0.323 | air | asphere |
| 7 | 7.306903102 | 0.789 | 1.544 / 55.96 | element 3, asphere |
| 8 | -12.53571621 | 0.485 | air | asphere |
| 9 | -1.958724362 | 1.285 | 1.544 / 55.96 | element 4, asphere |
| 10 | -2.390488568 | 0.025 | air | asphere |
| 11 | 2.507805473 | 0.595 | 1.544 / 55.96 | element 5, asphere |
| 12 | -7.073367628 | 0.364 | air | asphere |
| 13 | -5.081828457 | 0.448 | 1.642 / 22.46 | element 6, asphere |
| 14 | 4.16903487 | 0.725 | air | asphere |
| 15 | infinity | 0.2 | 1.517 / 64.13 |  |
| 16 | infinity | 1.499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.00000000007422 | -6.707218E-03 | 1.365528E-03 | -6.258332E-03 | 6.087025E-03 | -3.425526E-03 | 1.008759E-03 | -1.272809E-04 |
| 3 | -27.77007 | -1.457497E-02 | -2.897936E-02 | 2.873704E-02 | -1.670323E-02 | 5.815501E-03 | -1.136863E-03 | 9.402654E-05 |
| 5 | 6.624231 | -1.572678E-02 | -3.087097E-02 | 1.311051E-02 | -2.405838E-03 | -5.04754E-04 | 2.545168E-04 | -3.511814E-05 |
| 6 | 0.06337866 | -3.986675E-02 | 5.18941E-03 | -8.20793E-03 | 5.556497E-03 | -1.976745E-03 | 3.520008E-04 | -2.475658E-05 |
| 7 | -0.694719 | -2.92454E-02 | 1.159449E-02 | -3.301962E-03 | -1.092131E-03 | 8.119253E-04 | -1.492821E-04 | 8.891886E-06 |
| 8 | -0.7887069 | -2.772931E-02 | 3.153416E-03 | 2.434411E-03 | -7.959309E-04 | -4.533094E-05 | 4.71822E-05 | -4.776312E-06 |
| 9 | -0.367478 | 1.337101E-02 | 8.165527E-04 | 3.772921E-03 | -1.205663E-04 | -4.300978E-04 | 1.021044E-04 | -6.821594E-06 |
| 10 | -0.19243 | -8.468603E-02 | 5.870546E-02 | -2.03574E-02 | 4.456296E-03 | -5.741272E-04 | 3.691003E-05 | -6.874752E-07 |
| 11 | -1.694963 | 2.597001E-02 | -3.076164E-02 | 9.82301E-03 | -1.396116E-03 | 5.155947E-05 | 5.81797E-06 | -4.453503E-07 |
| 12 | 0.00000000041831 | 2.859859E-01 | -1.666808E-01 | 5.178545E-02 | -9.554118E-03 | 1.032047E-03 | -6.013991E-05 | 1.455499E-06 |
| 13 | -0.00000000015141 | 1.883591E-01 | -7.58863E-02 | 1.595974E-02 | -2.083287E-03 | 1.747274E-04 | -8.665735E-06 | 1.89099E-07 |
| 14 | -0.052732 | 4.734293E-02 | -2.306273E-02 | 4.151877E-03 | -3.988707E-04 | 2.114542E-05 | -5.8115E-07 | 6.32781E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.853 | mm | 0.0194 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.956 | mm | 0.0556 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.468 | mm | 0.0757 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.579 | mm | 0.0686 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 394.017 | mm | 3.15 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.468 | mm | 0.0277 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated -9.54784), `f_element6` (calculated -3.501): printed
  focal length is at the 555 nm reference wavelength, the indices are d-line values.
- **Doubtful value** `f_element4` (calculated 410.219): very weak lens (394), sensitive to the 555
  nm index against d-line indices.
