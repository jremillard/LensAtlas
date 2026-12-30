# Projection zoom lens with an image inside, 23 elements, 1 to 2.2 mm, f/2 to 3.18

- lens: US10788654B2/example-3
- source: US10788654B2
- example: Example 3, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 2.2
- f_number: 2 to 3.18
- half_field_deg: 68.7 to 49.8
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The
focal length is 1 to 2.2 mm at f/2 to 3.18, with a half field of 68.7 to 49.8 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 34.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d20 | d28 | d30 | d33 | d38 | d41 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 68.7 | 6.21 | 11.92 | 0.11 | 2.25 | 3.83 | 0.11 | 115.4567 |
| 2 | 1.56 | 2.46 | 59 | 6.25 | 5.32 | 2.36 | 2.13 | 2.65 | 5.72 | 115.4567 |
| 3 | 2.2 | 3.18 | 49.8 | 7.09 | 1.15 | 2.57 | 2.07 | 0.11 | 11.43 | 115.4567 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.0403 | 0.999 | 1.53158 / 55.08 | asphere |
| 2 | -4.6881 | 0.8297 | air | asphere |
| 3 | 19.1485 | 0.326 | 1.60311 / 60.64 |  |
| 4 | 3.6304 | 0.9924 | air |  |
| 5 | 5.6638 | 0.2999 | 1.58913 / 61.13 |  |
| 6 | 2.7462 | 1.6661 | air |  |
| 7 | -13.9172 | 2.2203 | 1.8044 / 39.59 |  |
| 8 | -9.4825 | 2.2698 | air |  |
| 9 | -15.0039 | 2.6642 | 1.80809 / 22.76 |  |
| 10 | -5.845 | 1.2307 | air |  |
| 11 | 11.0738 | 2.0761 | 1.43875 / 94.66 |  |
| 12 | -4.8838 | 0.2442 | 1.84666 / 23.78 |  |
| 13 | -6.863 | 0.0446 | air |  |
| 14 | 31.575 | 0.2443 | 1.84666 / 23.78 |  |
| 15 | 4.7241 | 2.6505 | 1.497 / 81.61 |  |
| 16 | -8.8735 | 0.7803 | air |  |
| 17 | -5.1336 | 1.2212 | 1.51007 / 56.24 | asphere |
| 18 | -4.2456 | 3.4224 | air | asphere |
| 19 | 8.3082 | 2.1531 | 1.755 / 52.32 |  |
| 20 | 41.0961 | d20 | air |  |
| 21 | -6.0291 | 0.6635 | 1.53172 / 48.84 |  |
| 22 | 24.8533 | 1.1629 | air |  |
| 23 | -21.5 | 3.1422 | 1.7552 / 27.51 |  |
| 24 | -7.5173 | 0.0444 | air |  |
| 25 | 8.7946 | 1.8919 | 1.804 / 46.58 |  |
| 26 | 38.9088 | 0.541 | air |  |
| 27 | -81.5191 | 0.333 | 1.5168 / 64.20 |  |
| 28 | 8.8497 | d28 | air |  |
| 29 | 20.7179 | 0.7872 | 1.72916 / 54.68 |  |
| 30 | -27.2645 | d30 | air |  |
| 31 | 4.7581 | 1.4263 | 1.7725 / 49.60 |  |
| 32 | -17.1095 | 0.2244 | 1.62004 / 36.26 |  |
| 33 | 3.2579 | d33 | air |  |
| 34 | infinity | 0.6659 | air | stop |
| 35 | -3.3143 | 0.222 | 1.85478 / 24.80 |  |
| 36 | -29.1789 | 0.0446 | air |  |
| 37 | -48.9097 | 1.0625 | 1.53775 / 74.70 |  |
| 38 | -3.7675 | d38 | air |  |
| 39 | 21.5354 | 1.6985 | 1.497 / 81.61 |  |
| 40 | -5.1752 | 0.2688 | 1.60311 / 60.64 |  |
| 41 | -9.431 | d41 | air |  |
| 42 | 15.6707 | 3.0745 | 1.89286 / 20.36 |  |
| 43 | -47.9109 | 2.2203 | air |  |
| 44 | infinity | 5.5508 | 1.51633 / 64.14 | plane plate |
| 45 | infinity | 0.111 | air |  |
| 46 | infinity | 0.6661 | 1.48749 / 70.24 | plane plate |
| 47 | infinity | 0.037 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.899423527 | -1.111208897391E-02 | 3.933859651679E-02 | -1.000546119825E-02 | -7.595417000069E-04 | 7.299264707964E-04 | -6.08018472031E-05 | -2.425955935995E-05 | 4.726726282203E-06 | 2.810910649902E-07 | -1.372613470757E-07 | 4.207163289706E-09 | 1.944224752209E-09 | -1.64517699858E-10 | -1.149328423016E-11 | 1.825529493094E-12 | -8.794541260009E-15 | -7.153947833845E-15 | 2.708551024032E-16 |
| 2 | -0.788801956 | -4.157765105297E-03 | 2.088979642499E-02 | -3.031984217788E-04 | -2.309315712966E-03 | 3.429606964983E-04 | 8.338356826428E-05 | -1.795566193318E-05 | -2.426192241463E-06 | 6.640267147325E-07 | 3.573316826676E-08 | -1.446185139906E-08 | -2.720983714725E-10 | 2.141596013514E-10 | -3.03013339886E-12 | -1.708687156627E-12 | 5.833484224811E-14 | 6.385909785857E-15 | -3.289093024177E-16 |
| 17 | 0 | -4.769498260039E-03 | 1.501274429953E-02 | -6.259638610385E-03 | -3.860396617454E-04 | 2.5905811947E-03 | -9.20767218459E-04 | -2.790905382281E-04 | 2.041733918139E-04 | 8.194177472307E-06 | -2.547135420044E-05 | 2.29313404149E-06 | 1.774664550482E-06 | -3.188473363277E-07 | -5.891787171096E-08 | 1.66269441161E-08 | 3.126009218368E-10 | -3.166399763451E-10 | 1.855742095512E-11 |
| 18 | 0 | 3.551067070701E-04 | 4.394501513035E-03 | 8.68159719724E-03 | -8.312133417475E-03 | 2.775101304962E-03 | 1.232843296827E-03 | -1.298181901135E-03 | 1.972070112329E-04 | 1.779049194122E-04 | -7.880426599563E-05 | -2.895194746682E-06 | 8.255774414307E-06 | -1.226392085066E-06 | -3.080194853897E-07 | 9.586110508611E-08 | -6.135577388858E-10 | -2.129843830861E-09 | 1.890757000932E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 9 |
| f_2 | focal length | position 2 | 1.56 | mm | 0.00624 | printed | Table 9 |
| f_3 | focal length | position 3 | 2.2 | mm | 0.0088 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
