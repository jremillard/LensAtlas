# Miniature camera lens, 4 elements, 2.11 mm, f/2.07

- lens: US8068290B1/embodiment-1
- source: US8068290B1
- example: Embodiment 1, page 8 of the PDF
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.07
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image pick-up optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.11 mm at f/2.07, with a
half field of 37.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.76418 | 0.871 | 1.544 / 55.9 | element 1, asphere |
| 2 | -1.13452 | 0.186 | air | asphere |
| 3 | -0.82588 | 0.3 | 1.634 / 23.8 | element 2, asphere |
| 4 | -3.9963 | 0.035 | air | asphere |
| 5 | -2.41711 | 0.661 | 1.53 / 55.8 | element 3, asphere |
| 6 | -0.82327 | 0.035 | air | asphere |
| 7 | 0.96576 | 0.402 | 1.53 / 55.8 | element 4, asphere |
| 8 | 0.65708 | 0.7 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.187 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.786 | -6.51409E-02 | -1.03519E-01 | -9.03164E-02 | 1.48333E-02 | -7.36628E-01 | -4.62567E-02 | 0 |
| 2 | -0.768324 | -1.44468E-01 | 4.30231E-01 | -1.09933E+00 | 1.06731E+00 | -5.05227E-01 | -2.01915E-02 | 0 |
| 3 | -0.923987 | -1.56685E-01 | 7.86547E-01 | -1.07946E+00 | 5.69476E-01 | 3.06102E-04 | 0 | 0 |
| 4 | -9.63443 | -1.63852E-01 | 2.56736E-01 | -1.74749E-01 | 3.77628E-02 | 4.3265E-03 | 0 | 0 |
| 5 | -1.01313 | 7.28523E-02 | -2.56712E-03 | 6.8251E-02 | -2.74525E-02 | 4.63246E-03 | 0 | 0 |
| 6 | -0.982862 | 1.58887E-01 | 2.6767E-02 | -2.76826E-02 | 2.61202E-02 | 7.17889E-03 | 0 | 0 |
| 7 | -1.20843 | -3.37887E-01 | 4.14175E-01 | -5.11989E-01 | 4.12055E-01 | -2.19307E-01 | 6.99696E-02 | -1.05812E-02 |
| 8 | -1.05165 | -8.36316E-01 | 1.36507E+00 | -1.83756E+00 | 1.72532E+00 | -1.10175E+00 | 4.66191E-01 | -1.24434E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | the lens table of Embodiment 1 |
| bf | paraxial focus from the last surface of the table |  | 0.187 | mm | 0.006 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 8 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US08068290-1.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.544 here, 1.53373 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.193756). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent lists a plane aperture stop 0.201 in front of surface 1. Use that place for the stop.
